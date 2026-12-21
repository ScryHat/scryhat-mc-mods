# Base Defense for Minecraft 26.4.1

Jars in this folder are for **Minecraft: Java Edition 26.4.1**. Back to [Base Defense](../README.md).

| Mod version | Fabric | NeoForge |
|---|---|---|
| 0.2.0 | [basedefense_26.4.1_fabric_0.2.0.jar](basedefense_26.4.1_fabric_0.2.0.jar) | [basedefense_26.4.1_neoforge_0.2.0.jar](basedefense_26.4.1_neoforge_0.2.0.jar) |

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
| NeoForge | 26.4.1.3-beta or newer (any 26.4.1.x build) |
| Java | 25 or newer (bundled with the official launcher; needed separately to run the NeoForge installer) |

See the [NeoForge installation guide](../../../README.md#installing-a-neoforge-mod).

## Changelog

### 0.2.0 (2026-12-19)
- **NeoForge support**: the first release with a NeoForge jar alongside the Fabric one, both built from the same code.
- Moved to Minecraft 26.4.1 (from 26.4), the version NeoForge targets.
- No gameplay changes from 0.1.0: the Ward Core, waves, mobs, rewards and `waves.json` work the same on both loaders.
- Worlds can't be moved between Fabric and NeoForge and keep the mod's saved data (fuel, banked rewards, layouts).
