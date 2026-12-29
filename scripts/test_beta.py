import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import zipfile

import beta
import import_beta as pilot


def archive(loader):
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w") as jar:
        jar.writestr("Example.class", b"fixture")
        if loader == "fabric":
            jar.writestr("fabric.mod.json", json.dumps({
                "id": "scryhat_treasure", "version": pilot.VERSION,
                "depends": {"minecraft": "26.2", "java": ">=25", "fabric-api": ">=0.156.0",
                            "fabricloader": ">=0.20.1"},
            }))
        else:
            jar.writestr("META-INF/neoforge.mods.toml", f"""
[[mods]]
modId = "scryhat_treasure"
version = "{pilot.VERSION}"
[[dependencies.scryhat_treasure]]
modId = "minecraft"
versionRange = "[26.2]"
[[dependencies.scryhat_treasure]]
modId = "neoforge"
versionRange = "[26.2.0.95,26.3)"
""")
    return data.getvalue()


class BetaTest(unittest.TestCase):
    def setUp(self):
        self.meta = dict(id="treasure", minecraft="26.2", version=pilot.VERSION, name="Treasure",
                         side="both", description="Example.", changelog="Test.", requirements={
                             loader: [dict(name=k, min=v) for k, v in deps.items()]
                             for loader, deps in beta.REQUIREMENTS.items()})
        self.sha = "a" * 40
        jars = {loader: archive(loader) for loader in beta.REQUIREMENTS}
        self.files = beta.release_files(self.meta, self.sha, 42, jars)
        repo = dict(id=beta.REPO_ID, full_name=beta.REPO, private=False)
        bot = dict(login="github-actions[bot]")
        ref = dict(ref="refs/tags/" + pilot.TAG, object=dict(type="commit", sha=self.sha))
        self.assets = [dict(name=name, size=len(data), digest="sha256:" + beta.digest(data),
                            id=i, uploader=bot, state="uploaded")
                       for i, (name, data) in enumerate(self.files.items())]
        self.run = dict(repository=repo, head_repository=repo, event="push", head_branch="main",
                        head_sha=self.sha, path=".github/workflows/beta.yml", conclusion="success",
                        referenced_workflows=[dict(path=pilot.WORKFLOW, sha=pilot.WORKFLOW_SHA)])
        self.responses = {
            "": repo, "git/matching-refs/tags/" + pilot.TAG: [ref], "git/ref/tags/" + pilot.TAG: ref,
            "releases/tags/" + pilot.TAG: dict(tag_name=pilot.TAG, prerelease=True, draft=False,
                                               author=bot, assets=self.assets),
            "actions/runs/42": self.run,
            **{f"releases/assets/{i}": data for i, data in enumerate(self.files.values())},
        }
        self.enterContext(patch.object(pilot, "api", lambda path, **kw: self.responses[path]))
        self.enterContext(patch.object(pilot, "metadata", return_value=self.meta))

    def test_import_twice_and_reject_conflict(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.chdir(tmp):
            pilot.install(*pilot.fetch())
            paths = [p for p in Path("mods").rglob("*") if p.is_file()]
            before = {p: p.stat().st_mtime_ns for p in paths}
            pilot.install(*pilot.fetch())
            self.assertEqual(before, {p: p.stat().st_mtime_ns for p in paths})
            jar = next(Path("mods").rglob("*.jar"))
            jar.write_bytes(b"existing")
            with self.assertRaisesRegex(ValueError, "overwrite"):
                pilot.install(*pilot.fetch())
            self.assertEqual(jar.read_bytes(), b"existing")

    def test_reject_invalid_provenance_or_path(self):
        self.run["head_branch"] = "feature"
        with self.assertRaisesRegex(ValueError, "main push"):
            pilot.fetch()
        self.run["head_branch"] = "main"
        self.assets[0]["name"] = "../foreign.jar"
        with self.assertRaisesRegex(ValueError, "asset set"):
            pilot.fetch()

    def test_reject_replaced_checksums_even_with_updated_asset_digest(self):
        asset = self.assets[-1]
        changed = b"x" * asset["size"]
        self.responses[f"releases/assets/{asset['id']}"] = changed
        with self.assertRaisesRegex(ValueError, "digest"):
            pilot.fetch()
        asset["digest"] = "sha256:" + beta.digest(changed)
        with self.assertRaisesRegex(ValueError, "checksum"):
            pilot.fetch()

    def test_reject_wrong_version_and_markup(self):
        for version in ("0.1.0", "0.1.0-beta.0", "../0.1.0-beta.1"):
            with self.assertRaises(ValueError):
                beta.validate_metadata({**self.meta, "version": version})
        with self.assertRaises(ValueError):
            beta.validate_metadata({**self.meta, "description": "<script>"})
        with self.assertRaisesRegex(ValueError, "ID/version"):
            beta.validate_jar(archive("fabric"), "fabric", "0.1.0-beta.2")


if __name__ == "__main__":
    unittest.main()
