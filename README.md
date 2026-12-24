# ScryHat Minecraft Mods

Ready-to-install Minecraft mod jars from ScryHat. Each jar is a finished release: download it, drop it in your
`mods` folder, and play.

**Easiest way to download:** <https://scryhat.github.io/scryhat-mc-mods/>. Pick your loader and Minecraft version,
tick the mods you want and get them in one zip, along with what else they need.

## Mods

| Mod | What it does | Minecraft | Loaders | Latest |
|---|---|---|---|---|
| [Base Defense](mods/basedefense/) (`basedefense`) | Craft and power a Ward Core to pull waves of mobs at your base; hold out to bank rewards. | 26.4.1, 26.4, 26.2 | Fabric, NeoForge | 0.2.0 |
| [Lockbox](mods/lockbox/) (`lockbox`) | Map-authored chest locks, skeleton keys and a timed lockpicking game. | 26.4.1, 26.4, 26.2 | Fabric, NeoForge | 0.2.1 |
| [Travel Restrictions](mods/travelrestrictions/) (`travelrestrictions`) | Restricts how players can travel. | 26.4.1 | Fabric, NeoForge | 0.2.0 |
| [Portal Outposts](mods/portaloutposts/) (`portaloutposts`) | Repaired ruined portals lead to a hostile piglin outpost in the Nether. | 26.4.1 | Fabric, NeoForge | 0.3.1 |

## Layout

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
highest mod version.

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
- **Minecraft: Java Edition** of the version in the file name. A jar for 26.4 will not load on any other version.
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
- **Minecraft: Java Edition** of the version in the file name. NeoForge is built for one exact Minecraft version,
  so a jar for 26.4.1 needs Minecraft 26.4.1, not 26.4.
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

## Adding a release (for maintainers)
1. Build the mod's release jars with its `./gradlew build`. A mod built for both loaders makes one jar per loader
   (Base Defense: `fabric/build/libs/` and `neoforge/build/libs/`). Use the plain jars, not the `-sources` ones.
2. Name each jar `<modid>_<minecraft version>_<loader>_<mod version>.jar`.
3. Put it in `mods/<modid>/<minecraft version>/`. For a new mod, create `mods/<modid>/README.md` like
   [Base Defense's](mods/basedefense/README.md): what the mod does, its source repo and a downloads table. For a new
   Minecraft version, create the folder with a README listing the loader, library and Java versions for each loader
   it has jars for.
   Add the same requirements to `mods/<modid>/mod.json` (create it for a new mod, like
   [Base Defense's](mods/basedefense/mod.json)): under `requirements`, the Minecraft version, then the loader, then a
   list of `{ "name", "min" }`. The download site merges these when several mods are picked.
4. Add the release to the **Changelog** in that version folder's README, newest first, with the date.
5. Keep earlier versions alongside the new one. Update the downloads table in the mod's README and the **Minecraft**
   and **Latest** columns in the table above.
6. Commit with a message like `basedefense 0.1.0 for Minecraft 26.4 (Fabric)` or `... (Fabric, NeoForge)`.

## The download site
<https://scryhat.github.io/scryhat-mc-mods/> is built from `site/` (plain HTML, CSS and JavaScript, no build step)
by the **Deploy site** workflow on every push to `main`. `scripts/build-site.mjs` finds every jar by the naming
standard, reads each mod's `mod.json`, and writes `mods.json` for the page. The **Details** link on
each mod opens the mod's README, without its `## Downloads` section, and **Changelog** opens the Changelog section of
that Minecraft version folder's README. The build fails if a jar's name doesn't match its folders, a mod has no
`mod.json` or README, or a version folder's README is missing or has no `## Changelog`. To preview it locally:

```
node scripts/build-site.mjs
python -m http.server 8000 --directory _site
```

then open <http://localhost:8000/>. GitHub Pages must be set to **Source: GitHub Actions** (Settings → Pages).
