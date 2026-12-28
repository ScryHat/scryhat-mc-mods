# Armor for Minecraft 26.2

Jars in this folder are for **Minecraft: Java Edition 26.2** and its patches. Back to [Armor](../README.md).

| Mod version | Fabric | NeoForge |
|---|---|---|
| 0.1.0 | [scryhatarmor_26.2_fabric_0.1.0.jar](scryhatarmor_26.2_fabric_0.1.0.jar) | [scryhatarmor_26.2_neoforge_0.1.0.jar](scryhatarmor_26.2_neoforge_0.1.0.jar) |

Needed on both the server and every client.

## Requirements

Works on Minecraft 26.2.

### Fabric
| Requirement | Version |
|---|---|
| Fabric Loader | 0.19.3 or newer |
| Fabric API | the build for your Minecraft version, 0.156.0+26.2 or newer |
| [Damage Types](../../damagetypes/) | 0.3.0 or newer |
| Java | 25 or newer (bundled with the official launcher) |

See the [Fabric installation guide](../../../README.md#installing-a-fabric-mod).

### NeoForge
| Requirement | Version |
|---|---|
| NeoForge | 26.2.0.41-beta or newer (any 26.2.x build) |
| [Damage Types](../../damagetypes/) | 0.3.0 or newer |
| Java | 25 or newer (bundled with the official launcher; needed separately to run the NeoForge installer) |

See the [NeoForge installation guide](../../../README.md#installing-a-neoforge-mod).

## Changelog

### 0.1.0 (2026-12-28)
First release, for Minecraft 26.1, 26.2, 26.3 and 26.4 on Fabric and NeoForge. Needs Damage Types 0.3.0 or newer.

- Installing it changes nothing: armor works as in the base game until you change something with `/armor`.
- Five formulas for how much armor blocks, each with its own numbers and its own armor and toughness for every piece.
- Toughness can work as in the base game, take a little off every hit, reduce knockback and staggers, or do nothing.
- Armor pieces can resist damage types or be weak to them. Off by default.
- Save a setup as a preset, and switch a world to it without a restart.
