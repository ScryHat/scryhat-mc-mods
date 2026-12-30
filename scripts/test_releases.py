import contextlib
import io
import json
from pathlib import Path
import shlex
from string import Template
import tempfile
import unittest
from unittest.mock import patch
import zipfile

import import_mods as catalog
import publish_mod as publisher
from release_assets import digest, release_files, validate_jar


ROOT = Path(__file__).resolve().parents[1]
PROJECTS = publisher.profiles(ROOT)
SHA = "a" * 40


def run_for(project, pin):
    return dict(repository={"id": project["id"]}, head_repository={"id": project["id"]},
                event="push", head_branch="main", head_sha=SHA, path=".github/workflows/release.yml",
                conclusion="success", referenced_workflows=[dict(
                    path=f"{publisher.CATALOG}/.github/workflows/publish-mod.yml@{pin}", sha=pin)])


class GuardTests(unittest.TestCase):
    def test_approved_pins_and_caller_identity(self):
        for project in PROJECTS.values():
            with self.subTest(repo=project["repository"]):
                catalog.check_run(project, run_for(project, catalog.VITALS_FIX), SHA)
                original = run_for(project, catalog.STANDARD)
                if project["repository"] == "ScryHat/vitals":
                    with self.assertRaisesRegex(ValueError, "revision"):
                        catalog.check_run(project, original, SHA)
                else:
                    catalog.check_run(project, original, SHA)
                with self.assertRaisesRegex(ValueError, "revision"):
                    catalog.check_run(project, run_for(project, "b" * 40), SHA)
                for bad in (dict(event="pull_request"), dict(head_branch="test"), dict(head_repository={"id": 7}),
                            dict(head_sha="c" * 40), dict(conclusion="failure")):
                    with self.assertRaisesRegex(ValueError, "main push"):
                        catalog.check_run(project, {**original, **bad}, SHA)

    def test_no_migration_or_duplicate_release(self):
        project = PROJECTS["ScryHat/lockbox"]
        event = dict(ref="refs/heads/main", after=SHA, before="b" * 40, created=False, deleted=False,
                     forced=False, repository=dict(full_name=project["repository"], id=project["id"], private=False))
        with patch.object(publisher, "intent_blob", side_effect=[None, "same", "same"]), \
                patch.object(publisher, "read_intent") as read:
            for _ in range(2):
                self.assertIsNone(publisher.requested(project, event, SHA))
            read.assert_not_called()
        with patch.object(publisher, "intent_blob", side_effect=["new", None] * 2), \
                patch.object(publisher, "read_intent", return_value=dict(version="0.3.2", channel="stable")), \
                patch.object(publisher, "api", side_effect=[
                    [{"ref": "refs/tags/v0.3.2"}], [], [],
                    dict(truncated=False, tree=[dict(path="mods/lockbox/26.2/lockbox_26.2_fabric_0.3.2.jar")])]):
            self.assertIsNone(publisher.requested(project, event, SHA))
            self.assertIsNone(publisher.requested(project, event, SHA))
        for bad in (dict(id=1), dict(visibility="private"), dict(archived=True)):
            source = dict(id=project["id"], full_name=project["repository"], archived=False,
                          visibility="public", default_branch="main")
            with patch.object(publisher, "api", return_value={**source, **bad}), self.assertRaises(ValueError):
                publisher.verify_source(project)

    def test_reject_wrong_channel_or_unsafe_notes(self):
        import base64
        for bad in (dict(version="0.1.0-beta.1"), dict(version="../1.0.0"), dict(version="1.0.0-SNAPSHOT"),
                    dict(changelog="<script>"), dict(channel="nightly"), dict(command="build")):
            data = dict(version="1.0.0", channel="stable", changelog="Fixes.")
            data.update(bad)
            with patch.object(publisher, "api", return_value={"content": base64.b64encode(json.dumps(data).encode())}):
                with self.assertRaises(ValueError):
                    publisher.read_intent("ScryHat/lockbox", "blob")

    def test_vitals_staging_and_catalog_layout(self):
        project = PROJECTS["ScryHat/vitals"]
        paths = catalog.destinations(project, "0.3.0")
        assets = {name: (ROOT / path).read_bytes() for name, path in paths.items()}
        self.assertEqual(len(set(paths.values())), 20)
        workflow = (ROOT / ".github/workflows/publish-mod.yml").read_text()
        # Resolve the workflow's copy source without executing shell code on a write runner.
        copy = next(line for line in workflow.splitlines() if '"$out/both.zip"' in line)
        for mc in project["lines"]:
            source = Template(shlex.split(copy)[1]).substitute(
                mc=mc, SLUG="vitals", VERSION="0.3.0", dir=f"build/{mc}/release/mods")
            self.assertEqual(source, f"build/{mc}/release/vitals_{mc}_both_0.3.0.zip")
        release_files(project, {"version": "0.3.0"}, SHA, 11, assets)
        assets["vitals_26.2_both_0.3.0.zip"] = assets["vitals_26.1_both_0.3.0.zip"]
        with self.assertRaisesRegex(ValueError, "Bundle"):
            release_files(project, {"version": "0.3.0"}, SHA, 11, assets)

    def test_pilot_receipt_and_embedded_version(self):
        folder = ROOT / "mods/treasure/26.2"
        version = "0.1.0-beta.1"
        receipt = (folder / f"v{version}.json").read_bytes()
        self.assertEqual(digest(receipt), catalog.PILOT_MANIFESTS[version])
        for name, expected in json.loads(receipt)["sha256"].items():
            self.assertEqual(digest((folder / name).read_bytes()), expected)
        jar = (folder / f"treasure_26.2_fabric_{version}.jar").read_bytes()
        requirements = PROJECTS["ScryHat/treasure"]["metadata"]["requirements"]["26.2"]["fabric"]
        with self.assertRaisesRegex(ValueError, "ID/version"):
            validate_jar(jar, "scryhat_treasure", "0.1.0-beta.2", "26.2", "fabric", requirements)


class ImportTests(unittest.TestCase):
    def setUp(self):
        self.project = PROJECTS["ScryHat/bard"]
        self.intent = dict(version="0.1.0", channel="stable", changelog="First release.")
        self.paths = catalog.destinations(self.project, "0.1.0")
        jars = {}
        for name in self.paths:
            data = io.BytesIO()
            with zipfile.ZipFile(data, "w") as jar:
                jar.writestr("Main.class", b"fixture")
                if "_fabric_" in name:
                    jar.writestr("fabric.mod.json", json.dumps(dict(id="scryhat_bard", version="0.1.0",
                                 depends={"minecraft": "26.2", "fabricloader": ">=0.20.1", "java": ">=25"})))
                else:
                    jar.writestr("META-INF/neoforge.mods.toml", """
[[mods]]
modId = "scryhat_bard"
version = "0.1.0"
[[dependencies.scryhat_bard]]
modId = "minecraft"
versionRange = "[26.2]"
[[dependencies.scryhat_bard]]
modId = "neoforge"
versionRange = "[26.2.0.95,26.3)"
""")
            jars[name] = data.getvalue()
        files = release_files(self.project, self.intent, SHA, 42, jars)
        bot = dict(login="github-actions[bot]")
        assets = [dict(name=name, size=len(data), digest="sha256:" + digest(data),
                       id=i, uploader=bot, state="uploaded") for i, (name, data) in enumerate(files.items())]
        self.release = dict(tag_name="v0.1.0", prerelease=False, draft=False, author=bot, assets=assets)
        self.responses = {
            "releases?per_page=100": [self.release], "git/ref/tags/v0.1.0": dict(object=dict(type="commit", sha=SHA)),
            "actions/runs/42": run_for(self.project, catalog.STANDARD),
            **{f"releases/assets/{i}": data for i, data in enumerate(files.values())},
        }
        self.enterContext(patch.object(catalog, "api", lambda repo, path, **kw: self.responses[path]))
        self.enterContext(patch.object(catalog, "verify_source"))
        self.enterContext(patch.object(catalog, "intent_blob", return_value="blob"))
        self.enterContext(patch.object(catalog, "read_intent", return_value=self.intent))
        self.enterContext(contextlib.chdir(self.enterContext(tempfile.TemporaryDirectory())))

    def test_install_once_and_reject_replacement(self):
        catalog.collect(self.project)
        files = [p for p in Path("mods").rglob("*") if p.is_file()]
        before = {p: p.stat().st_mtime_ns for p in files}
        catalog.collect(self.project)
        self.assertEqual(before, {p: p.stat().st_mtime_ns for p in files})
        jar = next(iter(self.paths.values()))
        jar.write_bytes(b"existing")
        with self.assertRaisesRegex(ValueError, "conflict"):
            catalog.collect(self.project)
        self.assertEqual(jar.read_bytes(), b"existing")

    def test_staged_jars_round_trip_without_publishing(self):
        folder = Path("incoming/release-26.2")
        folder.mkdir(parents=True)
        for i, loader in enumerate(("fabric", "neoforge")):
            (folder / f"{loader}.jar").write_bytes(self.responses[f"releases/assets/{i}"])
        with patch.object(publisher.subprocess, "run") as create:
            publisher.publish(self.project, self.intent, SHA, 42)
        args = create.call_args.args[0]
        self.assertEqual(args[:6], ["gh", "release", "create", "v0.1.0", "--repo", "ScryHat/bard"])
        self.assertNotIn("--prerelease", args)
        for asset in self.release["assets"]:
            self.responses[f"releases/assets/{asset['id']}"] = (Path("release") / asset["name"]).read_bytes()
        catalog.collect(self.project)
        for name, path in self.paths.items():
            self.assertEqual(path.read_bytes(), (Path("release") / name).read_bytes())

    def test_reject_invalid_path_and_replaced_checksums(self):
        asset = self.release["assets"][-1]
        asset["name"] = "../foreign.jar"
        with self.assertRaisesRegex(ValueError, "Unexpected assets"):
            catalog.collect(self.project)
        asset["name"] = "SHA256SUMS"
        changed = b"x" * asset["size"]
        self.responses[f"releases/assets/{asset['id']}"] = changed
        with self.assertRaisesRegex(ValueError, "digest"):
            catalog.collect(self.project)
        asset["digest"] = "sha256:" + digest(changed)
        with self.assertRaisesRegex(ValueError, "SHA256SUMS"):
            catalog.collect(self.project)
        self.assertFalse(Path("mods").exists())


if __name__ == "__main__":
    unittest.main()
