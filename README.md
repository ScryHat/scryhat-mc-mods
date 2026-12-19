# ScryHat Minecraft Mods

Ready-to-install Minecraft mod jars from ScryHat. Each jar is a finished release: download it, drop it in your
`mods` folder, and play.

## Mods

| Mod | Minecraft | Loader | Latest | What it does |
|---|---|---|---|---|
| Base Defense (`basedefense`) | 26.4 | Fabric | [0.1.0](Minecraft_26.4/basedefense_26.4_fabric_0.1.0.jar) | Craft and power a Ward Core to pull waves of mobs at your base; hold out to bank rewards. [Source](https://github.com/ScryHat/mc-base-defense) |

Every jar for a Minecraft version is in that version's folder, e.g. [`Minecraft_26.4/`](Minecraft_26.4/), which also lists
the exact loader and library versions those jars need.

## File naming

Every jar is named

```
<modid>_<minecraft version>_<loader>_<mod version>.jar
```

e.g. `basedefense_26.4_fabric_0.1.0.jar` is Base Defense 0.1.0 for Minecraft 26.4 on Fabric. Pick the jar whose
Minecraft version and loader match yours; if a mod has several versions, take the highest mod version.

## Installing a Fabric mod

### What you need
- **Minecraft: Java Edition** of the version in the file name. A jar for 26.4 will not load on any other version.
- **Fabric Loader**: the minimum version is listed in the Minecraft version's folder README.
- **Fabric API**: the matching build for your Minecraft version. Almost every Fabric mod needs it.
- **Java**: the official Minecraft Launcher brings its own, so you only need to install Java yourself for a
  dedicated server or a third-party launcher. The version needed is listed in the folder README.

### Single player (official Minecraft Launcher)
1. Run the Minecraft Launcher once with the target Minecraft version, so it is downloaded.
2. Download the Fabric installer from <https://fabricmc.net/use/installer/>, run it, choose the **Client** tab,
   pick the Minecraft version and click **Install**. This adds a `fabric-loader-<version>` profile to the launcher.
3. Open your mods folder, creating it if it isn't there:
   - Windows: `%APPDATA%\.minecraft\mods` (paste it into the File Explorer address bar)
   - macOS: `~/Library/Application Support/minecraft/mods`
   - Linux: `~/.minecraft/mods`
4. Download **Fabric API** for your Minecraft version from <https://modrinth.com/mod/fabric-api> and put the jar in
   `mods`.
5. Download the mod jar from this repo (open the file on GitHub and click **Download raw file**) and put it in `mods`.
6. In the launcher, pick the `fabric-loader-...` profile and click **Play**. The mod appears under **Mods** on
   the title screen if Mod Menu is installed, and its items are in the recipe book.

### Prism Launcher, MultiMC and similar
Create an instance for the Minecraft version, add Fabric as its loader (Edit instance → Version → Install Loader),
then drop Fabric API and the mod jar into the instance's **Mods** page.

### Multiplayer server
1. Install a Fabric server: run the Fabric installer's **Server** tab, or download the server launcher jar from
   <https://fabricmc.net/use/server/>. Start it once, accept the EULA in `eula.txt`, and start it again.
2. Put Fabric API and the mod jar into the server's `mods` folder and restart it.
3. **Every player who joins needs the same mod jar and Fabric API too.** Mods that add blocks or items (Base
   Defense adds the Ward Core) can't be used from an unmodded client; Fabric turns such players away when they
   join, naming the missing mod.

### Updating or removing
Delete the old jar from `mods` and drop in the new one. Don't keep two versions of the same mod in `mods`.
Removing a mod that adds blocks deletes those blocks from worlds the next time they load, so back up your world first.

### Troubleshooting
- **The game crashes or says a mod is incompatible**: the message names what is missing or mismatched. Usually it's
  a jar for another Minecraft version, a missing Fabric API, or an old Fabric Loader (run the installer again).
- **The mod doesn't seem to load**: check that you started the `fabric-loader-...` profile and not plain Minecraft,
  and that the jar is directly in `mods`, not in a subfolder.
- **Logs** are in `.minecraft/logs/latest.log` (or the server's `logs/latest.log`).

## Adding a release (for maintainers)
1. Build the mod's release jar (the mod's `./gradlew build`; it lands in `build/libs/`). Use the plain jar, not the
   `-sources` one.
2. Name it `<modid>_<minecraft version>_<loader>_<mod version>.jar`.
3. Put it in `Minecraft_<minecraft version>/`, creating the folder for a new Minecraft version with a README like
   the existing ones listing the loader, library and Java versions.
4. Keep earlier versions of a mod alongside the new one; update the **Latest** column in the table above.
5. Commit with a message like `basedefense 0.1.0 for Minecraft 26.4 (Fabric)`.
