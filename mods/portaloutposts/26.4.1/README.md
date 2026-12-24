# Portal Outposts for Minecraft 26.4.1

Jars in this folder are for **Minecraft: Java Edition 26.4.1**. Back to [Portal Outposts](../README.md).

| Mod version | Fabric | NeoForge |
|---|---|---|
| 0.3.1 | [portaloutposts_26.4.1_fabric_0.3.1.jar](portaloutposts_26.4.1_fabric_0.3.1.jar) | [portaloutposts_26.4.1_neoforge_0.3.1.jar](portaloutposts_26.4.1_neoforge_0.3.1.jar) |
| 0.3.0 | [portaloutposts_26.4.1_fabric_0.3.0.jar](portaloutposts_26.4.1_fabric_0.3.0.jar) | [portaloutposts_26.4.1_neoforge_0.3.0.jar](portaloutposts_26.4.1_neoforge_0.3.0.jar) |
| 0.2.0 | [portaloutposts_26.4.1_fabric_0.2.0.jar](portaloutposts_26.4.1_fabric_0.2.0.jar) | [portaloutposts_26.4.1_neoforge_0.2.0.jar](portaloutposts_26.4.1_neoforge_0.2.0.jar) |
| 0.1.0 | [portaloutposts_26.4.1_fabric_0.1.0.jar](portaloutposts_26.4.1_fabric_0.1.0.jar) | [portaloutposts_26.4.1_neoforge_0.1.0.jar](portaloutposts_26.4.1_neoforge_0.1.0.jar) |

On Fabric, needed on both the server and every client. On NeoForge, only the server needs it.

## Requirements

### Fabric
| Requirement | Version |
|---|---|
| Fabric Loader | 0.20.1 or newer |
| Fabric API | a 26.4.1 build, 0.170.0+26.4.1 or newer |
| Java | 25 or newer (bundled with the official launcher) |

See the [Fabric installation guide](../../../README.md#installing-a-fabric-mod).

### NeoForge
| Requirement | Version |
|---|---|
| NeoForge | 26.4.1.4-beta or newer (any 26.4.1.x build) |
| Java | 25 or newer (bundled with the official launcher; needed separately to run the NeoForge installer) |

See the [NeoForge installation guide](../../../README.md#installing-a-neoforge-mod).

## Changelog

### 0.3.1 (2026-12-24)
- Fixed lava getting into new outposts. Lava that was still flowing nearby, as it often is in newly generated parts of
  the Nether, could find a way around the blocks that hold it back.

### 0.3.0 (2026-12-24)
- With [Lockbox](https://github.com/ScryHat/scryhat-mc-mods/tree/main/mods/lockbox) installed, some chests in new
  outposts are locked, with harder locks in bigger outposts. Lockbox is optional.
- Settings for each outpost design in `config/portaloutposts.json`: how many piglins, brutes and chests there are, which
  loot the chests have and how much, and how likely and how hard their locks are.
- `portaloutposts:ruined_portals_only` (default `true`): game rule. Turn it off to let any portal lit in the Overworld
  lead to an outpost. It has no effect while Travel Restrictions limits lighting to ruined portals.

### 0.2.0 (2026-12-23)
Ruined portals now lead to anything from some rubble to a citadel.

- 24 outposts on 10 levels, picked at random with bigger ones a bit less likely, or sometimes just the portal. The
  original outpost is roomier, so its guards start further from the portal.
- Four modes for how big they get, with the game rule `portaloutposts:mode`:
  - `1`, world age (default): none for the first five days, then up to level 1, and up to level 10 from day 100.
    `portaloutposts:days_to_max_level` (default `100`) changes how long that takes.
  - `2`, distance: one level per 500 blocks between the ruined portal and the world spawn.
    `portaloutposts:blocks_per_level` (default `500`) changes that.
  - `3`, outposts found: each one a player finds raises the highest level by one for them.
  - `4`, chaos: any of them from the start, all equally likely.
- Where an outpost doesn't fit, a smaller one is built.
- Guards of a new outpost don't react until 4 seconds after you arrive and finish loading, unless you attack one.
- Better loot from level 5, and again from level 8.
- `portaloutposts:max_level` (default `10`) replaces the game rule `portaloutposts:outposts`. **If you had turned
  outposts off, set it to `0`**: the old setting is not carried over. Minecraft logs one error about the old rule the
  first time it loads a world that has it; other game rules are kept.
- Data packs: the structure `portaloutposts:outpost` is now `portaloutposts:outpost/outpost`.

### 0.1.0 (2026-12-23)
First release: repaired ruined portals lead to a fight.

- The first trip through a ruined portal in the Overworld builds a blackstone outpost around the portal the game creates
  in the Nether, guarded by four piglins and a piglin brute, with a loot chest in its keep.
- Outposts are only built on natural ground, never over a player's build, a fortress or an earlier outpost.
- `portaloutposts:outposts` (default `true`): game rule to turn this off.
- On Fabric, players need the mod too to join a server that has it. On NeoForge only the server needs it.
- Works on its own or with Travel Restrictions, whose default settings make ruined portals the only way to the Nether.
