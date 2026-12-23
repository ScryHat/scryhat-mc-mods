# Portal Outposts for Minecraft 26.4.1

Jars in this folder are for **Minecraft: Java Edition 26.4.1**. Back to [Portal Outposts](../README.md).

| Mod version | Fabric | NeoForge |
|---|---|---|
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

### 0.1.0 (2026-12-23)
First release: repaired ruined portals lead to a fight.

- The first trip through a ruined portal in the Overworld builds a blackstone outpost around the portal the game creates
  in the Nether, guarded by four piglins and a piglin brute, with a loot chest in its keep.
- Outposts are only built on natural ground, never over a player's build, a fortress or an earlier outpost.
- `portaloutposts:outposts` (default `true`): game rule to turn this off.
- On Fabric, players need the mod too to join a server that has it. On NeoForge only the server needs it.
- Works on its own or with Travel Restrictions, whose default settings make ruined portals the only way to the Nether.
