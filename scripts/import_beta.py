"""Pull the allowlisted public prerelease as data. Never check out or execute caller code."""

import json
from pathlib import Path

from beta import (MC, REPO, REPO_ID, REQUIREMENTS, SLUG, api, digest, jar_name,
                  metadata, release_files, require)


VERSION = "0.1.0-beta.1"
TAG = "v" + VERSION
WORKFLOW_SHA = "2a22b529d65a2309ba50815625d200c3958ba17e"
WORKFLOW = f"ScryHat/scryhat-mc-mods/.github/workflows/publish-beta.yml@{WORKFLOW_SHA}"


def check_run(run, sha):
    require(run["repository"]["id"] == run["head_repository"]["id"] == REPO_ID
            and run["event"] == "push" and run["head_branch"] == "main"
            and run["head_sha"] == sha and run["path"] == ".github/workflows/beta.yml"
            and run["conclusion"] == "success", "Not a successful main push by the allowed caller")
    require(any(w["path"] == WORKFLOW and w["sha"] == WORKFLOW_SHA
                for w in run["referenced_workflows"]), "Unexpected reusable workflow")


def fetch():
    repo = api("")
    require(repo["id"] == REPO_ID and repo["full_name"] == REPO and not repo["private"],
            "Wrong or non-public source repository")
    if not any(r["ref"] == f"refs/tags/{TAG}" for r in api(f"git/matching-refs/tags/{TAG}")):
        print(f"{TAG} not published yet")
        return None
    release = api(f"releases/tags/{TAG}")
    require(release["tag_name"] == TAG and release["prerelease"] and not release["draft"]
            and release["author"]["login"] == "github-actions[bot]", "Unexpected release or publisher")
    ref = api(f"git/ref/tags/{TAG}")["object"]
    require(ref["type"] == "commit", "Expected lightweight release tag")
    sha = ref["sha"]
    meta = metadata(sha)
    require(meta["version"] == VERSION, "Tag does not match beta.json")
    names = {jar_name(loader, VERSION) for loader in REQUIREMENTS} | {"manifest.json", "SHA256SUMS"}
    assets = release["assets"]
    require(len(assets) == len(names) and {a["name"] for a in assets} == names, "Unexpected asset set")
    files = {}
    for asset in assets:
        name = asset["name"]
        limit = 32 * 1024**2 if name.endswith(".jar") else 16384
        require(asset["state"] == "uploaded" and 0 < asset["size"] <= limit
                and asset["uploader"]["login"] == "github-actions[bot]", "Unexpected asset metadata")
        data = api(f"releases/assets/{int(asset['id'])}", raw=True)
        require(len(data) == asset["size"] and asset["digest"] == "sha256:" + digest(data),
                f"GitHub digest or size mismatch for {name}")
        files[name] = data
    run_id = json.loads(files["manifest.json"])["run"]
    require(type(run_id) is int and run_id > 0, "Invalid Actions run ID")
    check_run(api(f"actions/runs/{run_id}"), sha)
    jars = {loader: files[jar_name(loader, VERSION)] for loader in REQUIREMENTS}
    require(files == release_files(meta, sha, run_id, jars), "Manifest or checksum mismatch")
    return meta, files


def install(meta, files):
    project = Path("mods") / SLUG
    target = project / MC
    for folder in (project.parent, project, target):
        require(not folder.is_symlink(), "Catalog directory cannot be a symlink")
    source = f"https://github.com/{REPO}"
    link = f"{source}/releases/tag/{TAG}"
    info = {"name": meta["name"], "description": meta["description"], "source": source,
            "side": meta["side"], "requirements": {MC: meta["requirements"]}}
    downloads = "".join(f"- [{loader}]({MC}/{jar_name(loader, VERSION)})\n" for loader in REQUIREMENTS)
    readme = (f"# {meta['name']}\n\n{meta['description']}\n\n"
              f"**Beta:** Back up your world. Install the matching JAR on both client and server.\n\n"
              f"[Source]({source}) · [Release and checksums]({link})\n\n## Downloads\n\n{downloads}")
    requirements = "\n".join(f"- {loader}: " + ", ".join(f"{k} {v}+" for k, v in deps.items())
                             for loader, deps in REQUIREMENTS.items())
    notes = (f"# {meta['name']} for Minecraft {MC}\n\n{requirements}\n\n## Changelog\n\n"
             f"### [{VERSION}]({link})\n\n{meta['changelog']}\n")
    outputs = {
        project / "mod.json": (json.dumps(info, indent=2) + "\n").encode(),
        project / "README.md": readme.encode(),
        target / "README.md": notes.encode(),
        target / f"{TAG}.json": files["manifest.json"],
        **{target / jar_name(l, VERSION): files[jar_name(l, VERSION)] for l in REQUIREMENTS},
    }
    for path, data in outputs.items():
        require(not path.is_symlink() and (not path.exists() or path.read_bytes() == data),
                f"Refusing to overwrite {path}")
    target.mkdir(parents=True, exist_ok=True)
    for path, data in outputs.items():
        if not path.exists():
            with path.open("xb") as out:
                out.write(data)
            print(f"Added {path}")


if __name__ == "__main__":
    result = fetch()
    if result:
        install(*result)
