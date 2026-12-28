# Base Defense for Minecraft 26.2

Jars in this folder are for **Minecraft: Java Edition 26.2** and its patches. Back to [Base Defense](../README.md).

| Mod version | Fabric | NeoForge |
|---|---|---|
| 0.2.2 | [basedefense_26.2_fabric_0.2.2.jar](basedefense_26.2_fabric_0.2.2.jar) | [basedefense_26.2_neoforge_0.2.2.jar](basedefense_26.2_neoforge_0.2.2.jar) |
| 0.2.1 | [basedefense_26.2_fabric_0.2.1.jar](basedefense_26.2_fabric_0.2.1.jar) | [basedefense_26.2_neoforge_0.2.1.jar](basedefense_26.2_neoforge_0.2.1.jar) |
| 0.2.0 | [basedefense_26.2_fabric_0.2.0.jar](basedefense_26.2_fabric_0.2.0.jar) | [basedefense_26.2_neoforge_0.2.0.jar](basedefense_26.2_neoforge_0.2.0.jar) |

Needed on both the server and every client.

## Requirements

Works on Minecraft 26.2.

### Fabric
| Requirement | Version |
|---|---|
| Fabric Loader | 0.19.3 or newer |
| Fabric API | the build for your Minecraft version, 0.156.0+26.2 or newer |
| Java | 25 or newer (bundled with the official launcher) |

See the [Fabric installation guide](../../../README.md#installing-a-fabric-mod).

### NeoForge
| Requirement | Version |
|---|---|
| NeoForge | 26.2.0.41-beta or newer (any 26.2.x build) |
| Java | 25 or newer (bundled with the official launcher; needed separately to run the NeoForge installer) |

See the [NeoForge installation guide](../../../README.md#installing-a-neoforge-mod).

## Changelog

### 0.2.2 (2026-12-28)
- Now for Minecraft 26.1, 26.2, 26.3 and 26.4. One jar per loader covers each version and its patches.
- Nothing changes in the game from 0.2.1.

### 0.2.1 (2026-12-28)
- Fixed mobs under a base getting stuck: in a cave below it, they could restart their attack every tick and never dig.

### 0.2.0 (2026-12-21)
- **Minecraft 26.2 backport**, for Fabric and NeoForge.
- Same gameplay as 0.2.0 for Minecraft 26.4.1: the Ward Core, waves, mobs, rewards and `waves.json` work the same on both loaders.
- Worlds can't be moved between Fabric and NeoForge and keep the mod's saved data (fuel, banked rewards, layouts).
