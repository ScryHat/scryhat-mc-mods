# Travel Rework for Minecraft 26.4.1

Jars in this folder are for **Minecraft: Java Edition 26.4.1**. Back to [Travel Rework](../README.md).

| Mod version | Fabric | NeoForge |
|---|---|---|
| 0.3.0 | [travelrework_26.4.1_fabric_0.3.0.jar](travelrework_26.4.1_fabric_0.3.0.jar) | [travelrework_26.4.1_neoforge_0.3.0.jar](travelrework_26.4.1_neoforge_0.3.0.jar) |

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

### 0.3.0 (2026-12-27)
Travel Restrictions is now **Travel Rework**, to make room for new ways to travel as well as limits. Nothing plays
differently in this release.

The mod ID changed from `travelrestrictions` to `travelrework`. Remove the old jar from the server and every client.
Game rules now start with `travelrework:`, for example `travelrework:elytra_rockets`.

Worlds that used Travel Restrictions keep their game rules, saved portal exits and opened ruined portals. Going back
to Travel Restrictions afterwards isn't supported, so back up the world first.
