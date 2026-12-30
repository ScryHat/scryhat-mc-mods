"""Validate release data without extracting archives or loading caller code."""

import hashlib
import io
import json
import re
import tomllib
import zipfile


MAX_ASSET = 32 * 1024**2
VERSION = re.compile(r"(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}(-beta\.[1-9]\d*)?", re.ASCII)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def channel(version):
    match = VERSION.fullmatch(version)
    require(match, "Expected x.y.z or x.y.z-beta.N")
    return "beta" if match[1] else "stable"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def archive(data):
    require(0 < len(data) <= MAX_ASSET, "Invalid archive size")
    z = zipfile.ZipFile(io.BytesIO(data))
    names = z.namelist()
    require(len(names) == len(set(names)), "Duplicate archive entries")
    require(all(not n.startswith("/") and "\\" not in n and ":" not in n and ".." not in n.split("/")
                for n in names), "Invalid archive path")
    require(sum(e.file_size for e in z.infolist()) <= 128 * 1024**2 and z.testzip() is None,
            "Oversized or corrupt archive")
    return z


def validate_jar(data, mod_id, version, mc, loader, requirements, dependencies=None, constraints=None):
    minimum = {r["name"]: r["min"] for r in requirements}
    dependencies = dependencies or {}
    extra = {dependencies[name]: value for name, value in minimum.items()
             if not constraints and name not in ("Fabric Loader", "Fabric API", "NeoForge", "Java")}
    require(minimum["Java"] == "25", "Unsupported Java target")
    with archive(data) as jar:
        require(any(n.endswith(".class") for n in jar.namelist()), "Expected compiled JAR")
        if loader == "fabric":
            mod = json.loads(jar.read("fabric.mod.json"))
            require((mod["id"], mod["version"]) == (mod_id, version), "Wrong Fabric ID/version")
            deps = mod["depends"]
            require(deps["minecraft"] in (mc, "~" + mc), "Wrong Fabric Minecraft target")
            expected = {"fabricloader": ">=" + minimum["Fabric Loader"], "java": ">=25"}
            if "Fabric API" in minimum:
                api = minimum["Fabric API"]
                expected["fabric-api"] = "*" if api == "*" else ">=" + api
            expected.update({name: ">=" + value for name, value in extra.items()})
            require(deps == (constraints or {**expected, "minecraft": deps["minecraft"]}),
                    "Wrong Fabric dependencies")
        else:
            require(loader == "neoforge", "Unsupported loader")
            doc = tomllib.loads(jar.read("META-INF/neoforge.mods.toml").decode())
            require([(m["modId"], m["version"]) for m in doc["mods"]] == [(mod_id, version)],
                    "Wrong NeoForge ID/version")
            required = [d for d in doc["dependencies"][mod_id] if d.get("type", "required") == "required"]
            deps = {d["modId"]: d["versionRange"] for d in required}
            major, minor = mc.split(".")
            upper = f"{major}.{int(minor) + 1}"
            require(deps["minecraft"] in (f"[{mc}]", f"[{mc},{upper})"), "Wrong NeoForge Minecraft target")
            lower = minimum["NeoForge"]
            require(deps["neoforge"] in (f"[{lower},)", f"[{lower},{upper})"), "Wrong NeoForge minimum")
            expected = {"minecraft": deps["minecraft"], "neoforge": deps["neoforge"]}
            expected.update({name: f"[{value},)" for name, value in extra.items()})
            require(len(required) == len(deps) and deps == (constraints or expected), "Wrong NeoForge dependencies")


def release_files(profile, intent, sha, run_id, assets):
    version = intent["version"]
    slug = profile["slug"]
    expected = set()
    for mc in profile["lines"]:
        requirements = profile["metadata"]["requirements"][mc]
        for loader in ("fabric", "neoforge"):
            name = f"{slug}_{mc}_{loader}_{version}.jar"
            expected.add(name)
            require(name in assets, f"Missing {name}")
            validate_jar(assets[name], profile["modId"], version, mc, loader, requirements[loader],
                         profile.get("dependencies"), profile.get("constraints", {}).get(mc, {}).get(loader))
        if profile.get("bundle"):
            name = f"{slug}_{mc}_both_{version}.zip"
            expected.add(name)
            jars = {n for n in expected if n.startswith(f"{slug}_{mc}_") and n.endswith(".jar")}
            with archive(assets[name]) as z:
                require(set(z.namelist()) == jars and all(z.read(n) == assets[n] for n in jars),
                        "Bundle must contain exactly the two verified release JARs")
            for kind, folder in (("datapack", "data/"), ("resourcepack", "assets/")):
                name = f"{slug}_{mc}_{kind}_{version}.zip"
                expected.add(name)
                with archive(assets[name]) as z:
                    require("pack" in json.loads(z.read("pack.mcmeta"))
                            and any(n.startswith(folder) and not n.endswith("/") for n in z.namelist()),
                            f"Invalid {kind}")
    require(expected == assets.keys(), "Unexpected release asset set")
    files = {name: assets[name] for name in sorted(assets)}
    manifest = {
        "schema": 1, "repository": profile["repository"], "repositoryId": profile["id"],
        "commit": sha, "run": run_id, "release": intent, "slug": slug, "modId": profile["modId"],
        "lines": profile["lines"], "sha256": {k: digest(v) for k, v in files.items()},
    }
    files["manifest.json"] = (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode()
    files["SHA256SUMS"] = "".join(f"{digest(v)}  {k}\n" for k, v in files.items()).encode()
    return files
