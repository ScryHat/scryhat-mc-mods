# ScryHat Minecraft Downloads

**[Browse downloads](https://mcmods.scryhat.com/)** for Minecraft: Java Edition. Pick a type and Minecraft
version, then select one release or download several together. Only mods need a loader.

| Type | Install location | Guide |
|---|---|---|
| [Mods](https://mcmods.scryhat.com/?type=mods) | JAR in the instance's `mods/` | [Fabric](#installing-a-fabric-mod) or [NeoForge](#installing-a-neoforge-mod) |
| [Datapacks](https://mcmods.scryhat.com/?type=datapacks) | ZIP in the world's `datapacks/` | [World and server setup](datapacks/) |
| [Resource packs](https://mcmods.scryhat.com/?type=resourcepacks) | ZIP in the client's `resourcepacks/` | [Client setup](resourcepacks/) |

Extract a multi-download bundle once. Leave individual pack ZIPs intact.

Mods default to **Stable**. Choose [Beta for Minecraft 26.2](https://mcmods.scryhat.com/?type=mods&channel=beta&loader=fabric&mc=26.2)
to see prereleases, then pick Fabric or NeoForge. Switching channels clears your selection.
Back up your world before trying a beta.

## Mods

| Mod | What it does | Minecraft | Loaders | Latest |
|---|---|---|---|---|
| [Base Defense](mods/basedefense/) (`basedefense`) | Craft and power a Ward Core to pull waves of mobs at your base; hold out to bank rewards. | 26.4.1, 26.4, 26.3, 26.2, 26.1 | Fabric, NeoForge | 0.2.2 |
| [Lockbox](mods/lockbox/) (`lockbox`) | Map-authored chest locks, skeleton keys and a timed lockpicking game. | 26.4.1, 26.4, 26.3, 26.2, 26.1 | Fabric, NeoForge | 0.3.2 |
| [Travel](mods/travel/) (`travel`) | Reworks how players travel, with a game rule for each change. | 26.4.1, 26.4, 26.3, 26.2, 26.1 | Fabric, NeoForge | 0.2.3 |
| [Portal Outposts](mods/portaloutposts/) (`portaloutposts`) | Repaired ruined portals lead to a hostile piglin outpost in the Nether. | 26.4.1, 26.4, 26.3, 26.2, 26.1 | Fabric, NeoForge | 0.3.2 |
| [Vitals](mods/vitals/) (`vitals`) | Combat HUD with optional [Entity Label rules](datapacks/vitals/) and [border styles](resourcepacks/vitals/). Customize both in [HUD Studio](https://scryhat.github.io/vitals/). | 26.4.1, 26.4, 26.3, 26.2, 26.1.2, 26.1.1, 26.1 | Fabric, NeoForge | 0.3.0 |
| [Damage Types](mods/damagetypes/) (`damagetypes`) | Damage types for other mods to build on: physical, fire, frost, lightning, arcane, spirit and chaos, with resistances. | 26.4, 26.3, 26.2, 26.1 | Fabric, NeoForge | 0.3.0 |
| [Armor](mods/scryhatarmor/) (`scryhatarmor`) | Choose how armor works: the formula, what toughness does, and what each armor resists. Works like the base game until you change it. | 26.4, 26.3, 26.2, 26.1 | Fabric, NeoForge | 0.1.0 |
| [Experience](mods/scryhatexperience/) (`scryhatexperience`) | Change how much experience players gain and what each level costs. Only the server needs it. Works like the base game until you change it. | 26.4.1, 26.4, 26.3, 26.2, 26.1.2, 26.1.1, 26.1 | Fabric, NeoForge | 0.1.0 |
| [Campsites](mods/scryhatcampsites/) (`scryhatcampsites`) | Light the campfire of an abandoned camp to keep monsters from spawning around it, and fix its tent to sleep there until morning. Only the server needs it. | 26.4.1, 26.4, 26.3 | Fabric, NeoForge | 0.1.0 |
| [Fathoms](mods/scryhatfathoms/) (`scryhatfathoms`) | An ocean dimension about 1,000 blocks deep, with pressure, cold, diving gear and creatures of its own. Found through broken portals on the sea floor. | 26.4.1, 26.4, 26.3, 26.2, 26.1.2, 26.1.1, 26.1 | Fabric, NeoForge | 0.11.0 |

## Layout

`mods/`, `datapacks/` and `resourcepacks/` each group releases by project ID and then Minecraft version.
Each mod has its own folder under `mods/`, named after its mod id, with a README covering what the mod does and
where its source is. Inside, there is one folder per Minecraft version holding that version's jars and a README with
the loader, library and Java versions they need and the changelog:

```
mods/
  basedefense/
    README.md                               the mod: what it does, source repo, downloads
    mod.json                                name, description and requirements, for the download site
    26.4.1/
      README.md                             requirements and changelog for 26.4.1 releases
      basedefense_26.4.1_fabric_0.2.0.jar
      basedefense_26.4.1_neoforge_0.2.0.jar
    26.4/
      README.md
      basedefense_26.4_fabric_0.1.0.jar
```

## File naming

Every jar is named

```
<modid>_<minecraft version>_<loader>_<mod version>.jar
```

e.g. `basedefense_26.4.1_neoforge_0.2.0.jar` is Base Defense 0.2.0 for Minecraft 26.4.1 on NeoForge. `<loader>` is `fabric`
or `neoforge`. Pick the jar whose Minecraft version and loader match yours; if a mod has several versions, take the
highest mod version. Some jars also run on later patches of their Minecraft version (a 26.4 jar on 26.4.1): the README
beside the jar says so, and the [download site](https://mcmods.scryhat.com/) offers them for those versions too.

## Fabric or NeoForge?

They are two different mod loaders, and a mod jar only runs on the loader in its name: a `fabric` jar won't load on
NeoForge or the other way round. Use whichever your other mods (or your server) already use. Starting fresh,
either works:
- **Fabric** is lighter and usually updated within days of a Minecraft release. Most Fabric mods also need
  **Fabric API**.
- **NeoForge** is the home of most big content mods and modpacks. It needs nothing else installed.

Don't mix them: a Minecraft install or server runs one loader, so all its mods must be for that loader.

## Installing a Fabric mod

### What you need
- **Minecraft: Java Edition** of the version in the file name. Other versions only work
  if the README beside the jar lists them.
- **Fabric Loader**: the minimum version is listed in the README of the mod's Minecraft version folder.
- **Fabric API**: the matching build for your Minecraft version. Almost every Fabric mod needs it.
- **Java**: the official Minecraft Launcher brings its own, so you only need to install Java yourself for a
  dedicated server or a third-party launcher. The version needed is listed in that same README.

### Single player (official Minecraft Launcher)
1. Run the Minecraft Launcher once with the target Minecraft version, so it is downloaded.
2. Download the Fabric installer from <https://fabricmc.net/use/installer/> (on Windows take the `.exe`), run it,
   choose the **Client** tab, pick the Minecraft version and click **Install**. This adds a
   `fabric-loader-<version>` profile to the launcher.
3. Open your mods folder, creating it if it isn't there:
   - Windows: `%APPDATA%\.minecraft\mods` (paste it into the File Explorer address bar)
   - macOS: `~/Library/Application Support/minecraft/mods`
   - Linux: `~/.minecraft/mods`
4. Download **Fabric API** for your Minecraft version from <https://modrinth.com/mod/fabric-api> and put the jar in
   `mods`.
5. Download the mod jar from this repo (open the file on GitHub and click **Download raw file**) and put it in `mods`.
6. In the launcher, pick the `fabric-loader-...` profile and click **Play**. The mod's items are in the creative menu
   and the recipe book; with Mod Menu installed it is also listed under **Mods** on the title screen.

### Prism Launcher, MultiMC and similar
Create an instance for the Minecraft version, add Fabric as its loader (Edit instance → Version → Install Loader →
Fabric), then drop Fabric API and the mod jar into the instance's **Mods** page.

### Multiplayer server
1. Install a Fabric server: download the server launcher jar from <https://fabricmc.net/use/server/> (pick the
   Minecraft and loader versions) into an empty folder and start it with `java -jar <file>.jar nogui`. It stops
   at once the first time: set `eula=true` in `eula.txt` and start it again.
2. Put Fabric API and the mod jar into the server's `mods` folder and restart it.
3. **Every player who joins needs the same mod jar and Fabric API too.** Mods that add blocks or items (Base
   Defense adds the Ward Core) can't be used from an unmodded client; Fabric turns such players away when they
   join, naming the missing mod.

## Installing a NeoForge mod

### What you need
- **Minecraft: Java Edition** of the version in the file name. Other versions only work
  if the README beside the jar lists them. NeoForge itself is built for one exact Minecraft version.
- **NeoForge**: the minimum version is listed in the README of the mod's Minecraft version folder. Early in a Minecraft
  version NeoForge only has builds marked `beta`; those are fine to use.
- **Java**, to run the NeoForge installer (it is a `.jar`) and for a dedicated server. The version needed is
  listed in that same README; [Eclipse Temurin](https://adoptium.net/) is a good free build. The game itself
  runs on the Java the official launcher brings.

NeoForge mods need no extra library like Fabric API.

### Single player (official Minecraft Launcher)
1. Run the Minecraft Launcher once with the target Minecraft version, so it is downloaded.
2. Download the NeoForge installer for your Minecraft version: <https://neoforged.net/> links the latest, and
   <https://projects.neoforged.net/neoforged/neoforge> lists every build (pick one whose number starts with the
   Minecraft version, e.g. `26.4.1.x` for 26.4.1, and download its **Installer**).
3. Run the installer (double-click it, or `java -jar neoforge-<version>-installer.jar`), choose **Install client**
   and click **OK**. This adds a **NeoForge** profile to the launcher.
4. Open your mods folder, creating it if it isn't there:
   - Windows: `%APPDATA%\.minecraft\mods` (paste it into the File Explorer address bar)
   - macOS: `~/Library/Application Support/minecraft/mods`
   - Linux: `~/.minecraft/mods`
5. Download the mod jar from this repo (open the file on GitHub and click **Download raw file**) and put it in `mods`.
6. In the launcher, pick the **NeoForge** profile and click **Play**. The mod is listed under **Mods** on the title
   screen, and its items are in the creative menu and the recipe book.

If you also play Fabric, both use the same `mods` folder by default. Give each profile its own **Game directory**
(launcher → Installations → Edit) so their mods don't mix.

### Prism Launcher, MultiMC and similar
Create an instance for the Minecraft version, add NeoForge as its loader (Edit instance → Version → Install Loader →
NeoForge), then drop the mod jar into the instance's **Mods** page.

### Multiplayer server
1. Put the NeoForge installer in an empty folder and run `java -jar neoforge-<version>-installer.jar --installServer`
   there (or run it normally and choose **Install server**).
2. Start the server with `run.bat` (Windows) or `./run.sh` (macOS/Linux); add `nogui` to skip the server window.
   It stops at once the first time: set `eula=true` in `eula.txt` and start it again. Memory (e.g. `-Xmx4G`) goes in
   `user_jvm_args.txt`.
3. Put the mod jar into the server's `mods` folder and restart it.
4. **Every player who joins needs the same mod jar too**, installed on NeoForge. NeoForge turns away players who
   are missing a mod the server needs, naming it.

## Updating or removing a mod
Delete the old jar from `mods` and drop in the new one. Don't keep two versions of the same mod in `mods`.
Removing a mod that adds blocks deletes those blocks from worlds the next time they load, so back up your world first.
A world played with a mod on Fabric can't be moved to NeoForge (or back) and keep that mod's saved data:
pick one loader per world.

## Troubleshooting
- **The game crashes or says a mod is incompatible**: the message names what is missing or mismatched. Usually it's
  a jar for another Minecraft version or the other loader, a missing Fabric API (Fabric), or an old loader (run
  its installer again with a newer version).
- **The mod doesn't seem to load**: check that you started the `fabric-loader-...` or **NeoForge** profile and not
  plain Minecraft, and that the jar is directly in `mods`, not in a subfolder.
- **Logs** are in `.minecraft/logs/latest.log` (or the server's `logs/latest.log`). On a crash, the report is in
  `crash-reports/`.

## Publishing a mod release

**Ordinary pushes and migration branches do not publish.** To release, change the project's Gradle
version and add or change `release.json` at the root of the **mod repository** in the same push to
`main`. Use exactly these fields (example only):

```json
{"version":"1.2.3","channel":"stable","changelog":"Fixes a crash when reopening a world."}
```

Use `x.y.z` for stable or `x.y.z-beta.N` with `"channel":"beta"` for prereleases, starting at
`beta.1`. Use plain text for the changelog. The seven existing multi-line projects are stable-only,
Treasure is beta-only, and new projects remain unpublished until explicit release intent.
Both loader descriptors must match the requested version. A tag, draft or catalog version already
in use is not replaced. Use a new version for fixes. Do not add a catalog secret to a mod workflow.

After the project's checks pass, a read-only Java 25 build stages the Fabric and NeoForge JARs for
every approved base line. Single-line projects use `clean build`. Multi-line projects use `build
releaseJars` with `-Pmc` or `-Pminecraft` as appropriate. Newest-patch runs remain tests only.
Vitals uses `release` and `scripts/verify.py`; its combined ZIP contains exactly the two JARs.
Datapack and resource pack ZIPs have distinct GitHub asset names but retain their original names
in separate catalog folders. The HUD editor is independent.

The write job checks out only pinned publisher code and a snapshot of catalog policy, never caller
code. It checks the release intent again, validates the archives and creates `v<version>` in the
originating repository with `manifest.json` and `SHA256SUMS`. Betas are prereleases, never Latest.

## Importing and onboarding

[Import verified mod releases](.github/workflows/import-mods.yml) runs every six hours or manually on
catalog `main`. It checks public repository identity, the source tag, successful push run, reusable
workflow pin, committed intent, asset names, descriptors and hashes. Only the two original Treasure
manifests are accepted under the old pilot contract. Existing receipts and release files are retained.
New releases add their files and changelog entries; project overview tables are maintained separately.
The picker reads the generated catalog, not those tables.

Imports are serialized. A conflicting file or non-fast-forward push stops publication; review the
conflict and rerun, never force-push. An unchanged import skips deployment. A changed import calls
**Deploy site** directly because bot pushes do not trigger push workflows. If deployment alone fails,
retry the import with **Redeploy** checked.

1. Review the public repository name and numeric ID, catalog slug, embedded ID, channels, build
   layout and exact loader constraints in [mod-projects.json](scripts/mod-projects.json). Existing
   projects use their checked-in `mod.json`; new metadata stays in policy until first publication.
   Keep `worksOn` patch aliases and `optional` integrations in the catalog. Requirements use `min`
   (`*` means any compatible build) and optional exclusive `below`. The site lists a mod's `optional` integrations
   under **Suggested** while that mod is selected. Mods to suggest whatever is selected go in
   [mods/suggested.json](mods/suggested.json), in the same format; add new Minecraft versions there too.
2. Merge catalog policy before enabling a caller. Pin the publisher code commit in
   [publish-mod.yml](.github/workflows/publish-mod.yml), then allow the immutable workflow revision
   in [import_mods.py](scripts/import_mods.py). Preserve pinned commits. Vitals requires the corrected
   bundle layout. A policy-only change does not require repinning code.
3. In the caller's `.github/workflows/release.yml`, use a `push` trigger restricted to `main`.
   Keep existing checks read-only and use their real job IDs in `needs`. Example job:

   ```yaml
   publish:
     needs: [checks]
     permissions:
       contents: write
     uses: ScryHat/scryhat-mc-mods/.github/workflows/publish-mod.yml@9b1ae939d9d727101169365e461c5e1a09379263
   ```

4. Run `python3.13 -B scripts/test_releases.py` and `node scripts/build-site.mjs` locally.
   Do not add `release.json` when onboarding or change previously published versions.

## Adding a pack release

1. Choose [datapacks/](datapacks/) or [resourcepacks/](resourcepacks/). Create `<id>/README.md`
   with an overview, source, setup instructions and any companion downloads.
2. Add `<id>/pack.json` with required `name` and `description`, plus optional `source` and `side`:

   ```json
   {
     "name": "Pack name",
     "description": "What this pack changes.",
     "source": "https://github.com/OWNER/REPO",
     "side": "server"
   }
   ```

3. Add `<id>/<mc>/<id>_<mc>_<version>.zip` without a loader suffix. Use the same ID and Minecraft
   version as the folders. Keep previous releases and add dated notes under `## Changelog` in
   `<id>/<mc>/README.md`. Check the archive layout against the relevant guide above.
4. Build locally, then push to `main`. The site lists the newest version first within each type.

## The download site
<https://mcmods.scryhat.com/> is built from `site/` by **Deploy site** on every push to `main`.
`scripts/build-site.mjs` writes `mods.json` with separate `mods`, `datapacks` and `resourcepacks` arrays.
**Details** shows the project README without `## Downloads`; **Changelog** shows the selected Minecraft
version's changelog. Missing metadata, READMEs or changelog headings and mismatched release names fail the build.
To preview it locally:

```
node scripts/build-site.mjs
python -m http.server 8000 --directory _site
```

then open <http://localhost:8000/>. GitHub Pages must be set to **Source: GitHub Actions** (Settings → Pages).

## New Minecraft versions
**Check for new Minecraft versions** runs daily and opens an issue here for each new full release; snapshots,
pre-releases and release candidates are ignored. The issue says whether it is a patch or a new version, whether Fabric
API and NeoForge have builds for it, and which mods already cover it. Those details refresh daily until the issue
is closed. To preview the issues without opening any:

```
node scripts/check-minecraft-versions.mjs --dry-run --since 2026-12-01
```

GitHub pauses scheduled workflows in a public repository after 60 days without activity. If that happens, turn it back
on from the Actions tab.
