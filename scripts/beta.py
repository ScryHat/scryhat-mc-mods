"""Shared release contract. Only the publish job gets write access to the caller."""

import base64
import hashlib
import io
import json
import os
from pathlib import Path
import re
import subprocess
import tomllib
import zipfile


REPO = "ScryHat/treasure"
REPO_ID = 1514719473
SLUG = "treasure"
MOD_ID = "scryhat_treasure"
MC = "26.2"
REQUIREMENTS = {
    "fabric": {"Fabric Loader": "0.20.1", "Fabric API": "0.156.0", "Java": "25"},
    "neoforge": {"NeoForge": "26.2.0.95", "Java": "25"},
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def api(path, *, raw=False):
    args = ["gh", "api", f"repos/{REPO}/{path}".rstrip("/")]
    if raw:
        args.extend(["-H", "Accept: application/octet-stream"])
    data = subprocess.check_output(args)
    return data if raw else json.loads(data)


def metadata(sha):
    require(re.fullmatch("[0-9a-f]{40}", sha), "Invalid source SHA")
    blob = api(f"contents/beta.json?ref={sha}")
    require(blob["type"] == "file" and blob["size"] <= 8192, "Invalid beta.json")
    meta = json.loads(base64.b64decode(blob["content"]))
    validate_metadata(meta)
    return meta


def validate_metadata(meta):
    fixed = {"id": SLUG, "minecraft": MC, "name": "Treasure", "side": "both"}
    require(set(meta) == fixed.keys() | {"version", "description", "changelog", "requirements"},
            "Unexpected beta.json fields")
    require(all(meta[k] == v for k, v in fixed.items()), "Unexpected project or Minecraft target")
    require(re.fullmatch(r"(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}-beta\.[1-9]\d*",
                         meta["version"], re.ASCII), "Expected x.y.z-beta.N")
    for key in ("description", "changelog"):
        text = meta[key]
        require(0 < len(text.strip()) <= 1000 and text.isprintable() and not re.search(r"[<>\[\]`]", text),
                f"{key} must be a plain text paragraph")
    require(meta["requirements"].keys() == REQUIREMENTS.keys(), "Expected both loaders")
    for loader, expected in REQUIREMENTS.items():
        entries = meta["requirements"][loader]
        require(len(entries) == len(expected) and all(set(e) == {"name", "min"} for e in entries)
                and {e["name"]: e["min"] for e in entries} == expected, f"Invalid {loader} requirements")


def jar_name(loader, version):
    return f"{SLUG}_{MC}_{loader}_{version}.jar"


def validate_jar(data, loader, version):
    require(0 < len(data) <= 32 * 1024**2, "Invalid JAR size")
    with zipfile.ZipFile(io.BytesIO(data)) as jar:
        names = jar.namelist()
        require(len(set(names)) == len(names) and any(n.endswith(".class") for n in names),
                "Expected compiled JAR without duplicate entries")
        require(all(not n.startswith("/") and "\\" not in n and ".." not in n.split("/") for n in names),
                "Invalid archive path")
        require(sum(e.file_size for e in jar.infolist()) <= 128 * 1024**2 and jar.testzip() is None,
                "Oversized or corrupt JAR")
        if loader == "fabric":
            mod = json.loads(jar.read("fabric.mod.json"))
            require((mod["id"], mod["version"]) == (MOD_ID, version), "Wrong Fabric ID/version")
            expected = {"minecraft": MC, "fabricloader": ">=0.20.1", "fabric-api": ">=0.156.0", "java": ">=25"}
            require(all(mod["depends"].get(k) == v for k, v in expected.items()), "Wrong Fabric dependencies")
        else:
            doc = tomllib.loads(jar.read("META-INF/neoforge.mods.toml").decode())
            require([(m["modId"], m["version"]) for m in doc["mods"]] == [(MOD_ID, version)],
                    "Wrong NeoForge ID/version")
            deps = {d["modId"]: d["versionRange"] for d in doc["dependencies"][MOD_ID]}
            require(deps["minecraft"] == f"[{MC}]" and deps["neoforge"] == "[26.2.0.95,26.3)",
                    "Wrong NeoForge dependencies")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def release_files(meta, sha, run, jars):
    """Reconstructed independently on import; never derive output paths from remote filenames."""
    version = meta["version"]
    files = {}
    for loader in REQUIREMENTS:
        data = jars[loader]
        validate_jar(data, loader, version)
        files[jar_name(loader, version)] = data
    manifest = {"repository": REPO, "commit": sha, "run": run, "metadata": meta,
                "sha256": {name: digest(data) for name, data in files.items()}}
    files["manifest.json"] = (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode()
    files["SHA256SUMS"] = "".join(f"{digest(data)}  {name}\n" for name, data in files.items()).encode()
    return files


def publish():
    env = os.environ
    require(env["GITHUB_REPOSITORY"] == REPO and int(env["GITHUB_REPOSITORY_ID"]) == REPO_ID
            and env["GITHUB_EVENT_NAME"] == "push" and env["GITHUB_REF"] == "refs/heads/main",
            "Only the pilot's main pushes may publish")
    sha = env["GITHUB_SHA"]
    meta = metadata(sha)
    tag = "v" + meta["version"]
    jars = {loader: Path(f"incoming/{loader}.jar").read_bytes() for loader in REQUIREMENTS}
    files = release_files(meta, sha, int(env["GITHUB_RUN_ID"]), jars)
    refs = api(f"git/matching-refs/tags/{tag}")
    if any(ref["ref"] == f"refs/tags/{tag}" for ref in refs):
        release = api(f"releases/tags/{tag}")
        require(release["prerelease"] and not release["draft"] and
                {a["name"] for a in release["assets"]} == files.keys(), "Existing tag is not a complete beta")
        print(f"{tag} already published; not replacing it")
        return
    require(api("commits/main")["sha"] == sha, "Main advanced; only the current tip can publish")
    out = Path("release")
    out.mkdir()
    for name, data in files.items():
        (out / name).write_bytes(data)
    subprocess.run(["gh", "release", "create", tag, "--repo", REPO, "--target", sha,
                    "--prerelease", "--latest=false", "--title", f"Treasure {meta['version']} for {MC}",
                    "--notes", meta["changelog"], *map(str, sorted(out.iterdir()))], check=True)


if __name__ == "__main__":
    publish()
