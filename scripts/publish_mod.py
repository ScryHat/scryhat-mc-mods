"""Trusted publisher. Caller files are read as data only, never imported as code."""

import base64
import json
import os
from pathlib import Path
import re
import subprocess
import sys

from release_assets import channel, release_files, require


CATALOG = "ScryHat/scryhat-mc-mods"


def api(repo, path="", *, raw=False, paginate=False):
    args = ["gh", "api", f"repos/{repo}/{path}".rstrip("/")]
    if raw:
        args += ["-H", "Accept: application/octet-stream"]
    if paginate:
        args += ["--paginate", "--slurp"]
    data = subprocess.check_output(args)
    if raw:
        return data
    result = json.loads(data)
    return [item for page in result for item in page] if paginate else result


def profiles(root):
    config = json.loads((root / "scripts/mod-projects.json").read_text())
    projects = {}
    for name, entry in config.items():
        repo = "ScryHat/" + name
        slug = entry["slug"]
        require(re.fullmatch(r"[a-z0-9_-]+", slug), "Invalid catalog slug")
        metadata = entry.get("metadata")
        if metadata is None:
            metadata = json.loads((root / "mods" / slug / "mod.json").read_text())
        require(metadata["source"] == "https://github.com/" + repo, f"Wrong source for {slug}")
        for mc in entry["lines"]:
            require(re.fullmatch(r"26\.[1-4]", mc) and
                    set(metadata["requirements"][mc]) == {"fabric", "neoforge"}, f"Bad targets for {slug}")
        projects[repo] = {**entry, "repository": repo, "metadata": metadata}
    for key in ("slug", "id", "modId"):
        require(len({p[key] for p in projects.values()}) == len(projects), f"Duplicate {key}")
    return projects


def verify_source(profile):
    source = api(profile["repository"])
    require(source["id"] == profile["id"] and source["full_name"] == profile["repository"]
            and source["visibility"] == "public" and not source["archived"]
            and source["default_branch"] == "main", "Source identity or visibility changed")


def intent_blob(repo, sha):
    require(re.fullmatch("[0-9a-f]{40}", sha), "Bad commit")
    tree = api(repo, "git/trees/" + sha)
    require(not tree["truncated"], "Incomplete source tree")
    for entry in tree["tree"]:
        if entry["path"] == "release.json":
            require(entry["mode"] == "100644" and entry["size"] <= 8192, "Invalid release.json")
            return entry["sha"]
    return None


def read_intent(repo, blob):
    data = api(repo, "git/blobs/" + blob)
    intent = json.loads(base64.b64decode(data["content"]))
    require(set(intent) == {"version", "channel", "changelog"}, "Unexpected release.json fields")
    require(channel(intent["version"]) == intent["channel"], "Release channel and version disagree")
    text = intent["changelog"]
    require(0 < len(text.strip()) <= 1000 and text.isprintable() and not re.search(r"[<>\[\]`]", text),
            "Use a plain text changelog paragraph")
    return intent


def requested(profile, event, sha):
    repo = profile["repository"]
    require(event["ref"] == "refs/heads/main" and event["after"] == sha
            and event["repository"]["full_name"] == repo and event["repository"]["id"] == profile["id"]
            and not event["repository"]["private"], "Wrong push identity")
    if event["created"] or event["deleted"] or event["forced"]:
        return None
    blob = intent_blob(repo, sha)
    if not blob or blob == intent_blob(repo, event["before"]):
        return None
    intent = read_intent(repo, blob)
    require(intent["channel"] in profile["channels"], "Channel not approved for this project")
    tag = "v" + intent["version"]
    if any(r["ref"] == "refs/tags/" + tag for r in api(repo, "git/matching-refs/tags/" + tag)):
        print(f"{tag} is already reserved; not publishing")
        return None
    if any(r["tag_name"] == tag for r in api(repo, "releases?per_page=100", paginate=True)):
        print(f"{tag} has an existing draft or release; not publishing")
        return None
    tree = api(CATALOG, "git/trees/main?recursive=1")
    require(not tree["truncated"], "Incomplete catalog tree")
    if any(e["path"].startswith(f"mods/{profile['slug']}/") and e["path"].endswith(f"_{intent['version']}.jar")
           for e in tree["tree"]):
        print("Already cataloged; not republishing")
        return None
    require(api(repo, "commits/main")["sha"] == sha, "Main advanced; refusing stale publication")
    return intent


def publish(profile, intent, sha, run_id):
    version = intent["version"]
    incoming = Path("incoming")
    assets = {}
    require({f.name for f in incoming.iterdir()} == {f"release-{mc}" for mc in profile["lines"]},
            "Unexpected build matrix")
    for mc in profile["lines"]:
        folder = incoming / f"release-{mc}"
        for file in folder.iterdir():
            require(file.is_file() and not file.is_symlink(), "Unexpected staged path")
            require(file.name in ("fabric.jar", "neoforge.jar", "both.zip", "datapack.zip", "resourcepack.zip"),
                    "Unknown staged file")
            assets[f"{profile['slug']}_{mc}_{file.stem}_{version}{file.suffix}"] = file.read_bytes()
    files = release_files(profile, intent, sha, run_id, assets)
    out = Path("release")
    out.mkdir()
    for name, data in files.items():
        (out / name).write_bytes(data)
    flags = ["--prerelease", "--latest=false"] if intent["channel"] == "beta" else []
    subprocess.run(["gh", "release", "create", "v" + version, "--repo", profile["repository"],
                    "--target", sha, *flags, "--title", f"{profile['metadata']['name']} {version}",
                    "--notes=" + intent["changelog"], *map(str, sorted(out.iterdir()))], check=True)


def main(mode):
    env = os.environ
    require(env["GITHUB_EVENT_NAME"] == "push" and env["GITHUB_REF"] == "refs/heads/main",
            "Only main pushes can publish")
    profile = profiles(Path("policy"))[env["GITHUB_REPOSITORY"]]
    require(int(env["GITHUB_REPOSITORY_ID"]) == profile["id"], "Repository ID mismatch")
    verify_source(profile)
    sha = env["GITHUB_SHA"]
    intent = requested(profile, json.loads(Path(env["GITHUB_EVENT_PATH"]).read_text()), sha)
    if not intent:
        print("No new release requested")
        return
    if mode == "plan":
        with open(env["GITHUB_OUTPUT"], "a") as out:
            print("lines=" + json.dumps(profile["lines"]), file=out)
            print("multi=" + str(len(profile["lines"]) > 1).lower(), file=out)
            print("version=" + intent["version"], file=out)
            print("slug=" + profile["slug"], file=out)
    elif mode == "publish":
        publish(profile, intent, sha, int(env["GITHUB_RUN_ID"]))
    else:
        raise ValueError("Unknown publisher phase")


if __name__ == "__main__":
    main(sys.argv[1])
