# Travel Restrictions for Minecraft 26.4.1

Jars in this folder are for **Minecraft: Java Edition 26.4.1**. Back to [Travel Restrictions](../README.md).

| Mod version | Fabric | NeoForge |
|---|---|---|
| 0.2.0 | [travelrestrictions_26.4.1_fabric_0.2.0.jar](travelrestrictions_26.4.1_fabric_0.2.0.jar) | [travelrestrictions_26.4.1_neoforge_0.2.0.jar](travelrestrictions_26.4.1_neoforge_0.2.0.jar) |
| 0.1.0 | [travelrestrictions_26.4.1_fabric_0.1.0.jar](travelrestrictions_26.4.1_fabric_0.1.0.jar) | [travelrestrictions_26.4.1_neoforge_0.1.0.jar](travelrestrictions_26.4.1_neoforge_0.1.0.jar) |

Needed on both the server and every client.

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

### 0.2.0 (2026-12-23)
Limits on Nether portals. Both are game rules, set per world. On Fabric, players need the mod too to join a server
that has it. On NeoForge they can join without it, and these two rules still work.

- `travelrestrictions:nether_portals_anywhere` (default `false`): Nether portals can be lit anywhere. When off, they
  can only be lit in the original frame of a ruined portal, in the Overworld or the Nether: same place and size, with
  crying obsidian replaced. The game still creates exit portals as usual, and those can be relit where they were.
  When a complete frame doesn't light, players nearby see an ominous message above the hotbar.
- `travelrestrictions:nether_exits_move` (default `false`): portal exits can change, as in vanilla. When off, the first
  exit of an Overworld portal, or of a Nether ruined portal, is saved and never moves. If it's destroyed, using the
  portal rebuilds it in the same place, replacing any blocks in the way (they drop as items).

The first time each ruined portal is lit, it opens with lightning (harmless), soul flames climbing the frame, a
heartbeat and a burst from the portal.

Portals already lit keep working, and their exit is saved the next time they're used.

### 0.1.0 (2026-12-22)
First release: limits on what can speed up Elytra flight. Each is a game rule, set per world.

- `travelrestrictions:elytra_rockets` (default `false`): firework rockets boost Elytra. When off, using one while
  gliding does nothing and doesn't use it up.
- `travelrestrictions:elytra_riptide` (default `true`): riptide tridents work while wearing an Elytra.
- `travelrestrictions:elytra_wind_charges` (default `true`): wind charges can be thrown while gliding.
