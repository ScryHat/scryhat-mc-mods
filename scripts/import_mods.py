"""Import approved public GitHub releases as data. No caller checkout or archive extraction."""

import json
from pathlib import Path

from publish_mod import CATALOG, api, intent_blob, profiles, read_intent, verify_source
from release_assets import MAX_ASSET, VERSION, channel, digest, release_files, require


STANDARD = "a2a37050120c1d9899409e52a5f5f55d3695a6cb"
VITALS_FIX = "9b1ae939d9d727101169365e461c5e1a09379263"
PILOT = "2a22b529d65a2309ba50815625d200c3958ba17e"
# These are the only pre-release.json manifests accepted, pinned by SHA-256.
PILOT_MANIFESTS = {
    "0.1.0-beta.1": "7b340664f1fb1dac2551c5cc3d133dcdd7388b759edcbed6f5a7782363b6059a",
    "0.1.0-beta.2": "2fc6fcc2441f686f9553660bc43e1477a0176b4e4200682859ad4100ee4a48c3",
}


def check_run(profile, run, sha, pilot=False):
    caller = "beta" if pilot else "release"
    require(run["repository"]["id"] == run["head_repository"]["id"] == profile["id"]
            and run["event"] == "push" and run["head_branch"] == "main"
            and run["head_sha"] == sha and run["path"] == f".github/workflows/{caller}.yml"
            and run["conclusion"] == "success", "Expected successful source main push")
    pins = {VITALS_FIX} if profile["repository"] == "ScryHat/vitals" else {STANDARD, VITALS_FIX}
    if pilot:
        require(profile["repository"] == "ScryHat/treasure", "Unexpected pilot repository")
        pins = {PILOT}
    workflow = "publish-beta" if pilot else "publish-mod"
    path = f"{CATALOG}/.github/workflows/{workflow}.yml@"
    require(any(w["sha"] in pins and w["path"] == path + w["sha"] for w in run["referenced_workflows"]),
            "Unapproved reusable workflow revision")


def destinations(profile, version):
    slug = profile["slug"]
    result = {}
    for mc in profile["lines"]:
        for loader in ("fabric", "neoforge"):
            name = f"{slug}_{mc}_{loader}_{version}.jar"
            result[name] = Path("mods", slug, mc, name)
        if profile.get("bundle"):
            name = f"{slug}_{mc}_both_{version}.zip"
            result[name] = Path("mods", slug, mc, name)
            for kind in ("datapack", "resourcepack"):
                result[f"{slug}_{mc}_{kind}_{version}.zip"] = Path(
                    kind + "s", slug, mc, f"{slug}_{mc}_{version}.zip")
    return result


def fetch(profile, release, version, paths):
    repo = profile["repository"]
    require(channel(version) in profile["channels"] and release["prerelease"] == (channel(version) == "beta")
            and not release["draft"] and release["tag_name"] == "v" + version
            and release["author"]["login"] == "github-actions[bot]", "Release identity or channel mismatch")
    ref = api(repo, "git/ref/tags/v" + version)["object"]
    require(ref["type"] == "commit", "Expected lightweight source tag")
    sha = ref["sha"]
    assets = release["assets"]
    expected = set(paths) | {"manifest.json", "SHA256SUMS"}
    require(len(assets) == len(expected) and {a["name"] for a in assets} == expected, "Unexpected assets")
    files = {}
    for asset in assets:
        name = asset["name"]
        limit = MAX_ASSET if name in paths else 16384
        require(asset["state"] == "uploaded" and 0 < asset["size"] <= limit
                and asset["uploader"]["login"] == "github-actions[bot]", "Unexpected asset metadata")
        data = api(repo, f"releases/assets/{int(asset['id'])}", raw=True)
        require(len(data) == asset["size"] and asset["digest"] == "sha256:" + digest(data),
                f"Asset digest or size mismatch: {name}")
        files[name] = data

    manifest = json.loads(files["manifest.json"])
    run_id = manifest["run"]
    require(type(run_id) is int and run_id > 0 and manifest["commit"] == sha
            and manifest["repository"] == repo, "Invalid manifest origin")
    pilot = repo == "ScryHat/treasure" and version in PILOT_MANIFESTS
    check_run(profile, api(repo, f"actions/runs/{run_id}"), sha, pilot)
    if pilot:
        require(digest(files["manifest.json"]) == PILOT_MANIFESTS[version], "Changed pilot manifest")
        intent = {"version": version, "channel": "beta", "changelog": manifest["metadata"]["changelog"]}
    else:
        blob = intent_blob(repo, sha)
        require(blob, "Missing committed release.json")
        intent = read_intent(repo, blob)
        require(intent["version"] == version, "Tag does not match release.json")
    rebuilt = release_files(profile, intent, sha, run_id, {name: files[name] for name in paths})
    if pilot:
        require(json.loads(rebuilt["manifest.json"])["sha256"] == manifest["sha256"], "Changed pilot JAR")
        rebuilt["manifest.json"] = files["manifest.json"]
        rebuilt["SHA256SUMS"] = "".join(f"{digest(data)}  {name}\n" for name, data in rebuilt.items()
                                         if name != "SHA256SUMS").encode()
    require(files == rebuilt, "Manifest or SHA256SUMS mismatch")
    return intent, files


def check_path(path):
    require(not any(p.is_symlink() for p in (path, *path.parents)), f"Refusing symlink: {path}")


def install(profile, intent, files, paths, receipt):
    version = intent["version"]
    project = Path("mods", profile["slug"])
    meta = profile["metadata"]
    source = meta["source"]
    outputs = {dest: files[name] for name, dest in paths.items()}
    outputs[receipt] = files["manifest.json"]
    metadata = project / "mod.json"
    readme = project / "README.md"
    for path in (*outputs, metadata, readme):
        check_path(path)
    if metadata.exists():
        require(json.loads(metadata.read_bytes()) == meta, f"Review metadata changes for {project}")
    else:
        outputs[metadata] = (json.dumps(meta, indent=2) + "\n").encode()
    for path, data in outputs.items():
        require(not path.exists() or path.read_bytes() == data, f"Refusing to overwrite {path}")
    if receipt.exists():
        require(all(p.exists() for p in outputs), "Incomplete previously imported release")
        return
    require(not any(p.exists() for p in paths.values()), "Version already exists without this receipt")
    link = f"[{version}]({source}/releases/tag/v{version})"
    if not readme.exists():
        outputs[readme] = (f"# {meta['name']}\n\n{meta['description']}\n\n[Source]({source})\n\n"
                           f"## Downloads\n\n[All releases]({source}/releases)\n").encode()
    notes = {}
    for directory in sorted({p.parent for p in paths.values()}):
        path = directory / "README.md"
        check_path(path)
        text = path.read_text() if path.exists() else f"# {meta['name']} for Minecraft {directory.name}\n\n## Changelog\n"
        header, marker, history = text.partition("## Changelog\n")
        require(marker and link not in history, f"Review changelog for {directory}")
        links = " · ".join(f"[{p.name}]({p.name}?raw=1)" for p in paths.values() if p.parent == directory)
        notes[path] = f"{header}{marker}\n### {link}\n\n{intent['changelog']}\n\n{links}\n{history}"
    for path, data in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as out:
            out.write(data)
    for path, text in notes.items():
        path.write_text(text)
    print(f"Imported {project} {version}")


def collect(profile):
    verify_source(profile)
    repo = profile["repository"]
    releases = api(repo, "releases?per_page=100", paginate=True)
    for release in reversed(releases):
        tag = release["tag_name"]
        if (release["draft"] or not tag.startswith("v") or not VERSION.fullmatch(tag[1:])
                or not any(a["name"] == "manifest.json" for a in release["assets"])):
            continue
        version = tag[1:]
        paths = destinations(profile, version)
        receipt = Path("mods", profile["slug"], tag + ".json")
        if repo == "ScryHat/treasure" and version in PILOT_MANIFESTS:
            receipt = receipt.parent / "26.2" / receipt.name
        check_path(receipt)
        if receipt.exists():
            # Retain historical receipts even when old Actions runs expire.
            manifest = json.loads(receipt.read_bytes())
            sums = {a["name"]: a["digest"] for a in release["assets"]}
            require(sums.get("manifest.json") == "sha256:" + digest(receipt.read_bytes()),
                    f"Published manifest changed for {repo} {tag}")
            for name, path in paths.items():
                check_path(path)
                require(sums.get(name) == "sha256:" + manifest["sha256"][name] == "sha256:" + digest(path.read_bytes()),
                        f"Release conflict: {path}")
            continue
        intent, files = fetch(profile, release, version, paths)
        install(profile, intent, files, paths, receipt)


if __name__ == "__main__":
    for project in profiles(Path(".")).values():
        collect(project)
