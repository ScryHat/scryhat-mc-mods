# Base Defense for Minecraft 26.4

Jars in this folder are for **Minecraft: Java Edition 26.4** and its patches. Back to [Base Defense](../README.md).

| Mod version | Fabric | NeoForge |
|---|---|---|
| 0.2.2 | [basedefense_26.4_fabric_0.2.2.jar](basedefense_26.4_fabric_0.2.2.jar) | [basedefense_26.4_neoforge_0.2.2.jar](basedefense_26.4_neoforge_0.2.2.jar) |
| 0.2.1 | [basedefense_26.4_fabric_0.2.1.jar](basedefense_26.4_fabric_0.2.1.jar) | [basedefense_26.4_neoforge_0.2.1.jar](basedefense_26.4_neoforge_0.2.1.jar) |
| 0.1.0 | [basedefense_26.4_fabric_0.1.0.jar](basedefense_26.4_fabric_0.1.0.jar) | none |

Needed on both the server and every client.

## Requirements

Works on Minecraft 26.4 and 26.4.1.

### Fabric
| Requirement | Version |
|---|---|
| Fabric Loader | 0.20.1 or newer |
| Fabric API | the build for your Minecraft version, 0.169.4+26.4 or newer |
| Java | 25 or newer (bundled with the official launcher) |

See the [Fabric installation guide](../../../README.md#installing-a-fabric-mod).

### NeoForge
| Requirement | Version |
|---|---|
| NeoForge | 26.4.0.34-beta or newer (any 26.4.x build) |
| Java | 25 or newer (bundled with the official launcher; needed separately to run the NeoForge installer) |

See the [NeoForge installation guide](../../../README.md#installing-a-neoforge-mod).

## Changelog

### 0.2.2 (2026-12-28)
- Now for Minecraft 26.1, 26.2, 26.3 and 26.4. One jar per loader covers each version and its patches.
- Nothing changes in the game from 0.2.1.

### 0.2.1 (2026-12-28)
- Works on Minecraft 26.4 as well as 26.4.1, with one jar per loader for both.
- Fixed mobs under a base getting stuck: in a cave below it, they could restart their attack every tick and never dig.

### 0.1.0 (2026-12-19)
First release, Fabric only.
- **Ward Core** block, crafted from amethyst shards, emeralds, gold ingots and an ominous bottle. Powered with fuel
  counted in waves (redstone 1, amethyst shard 2, emerald 5, ominous bottle 10; up to 50), it summons timed waves
  of mobs that grow and mix in more mob types as the run goes on. A boss bar shows the wave and the countdown.
- **Rewards** banked each wave the core holds out, shown on the sidebar and paid out when the run ends or on a
  sneak-right-click with an empty hand. A mob striking the core loses the bank and the fuel.
- Wave mobs drop bonus experience by wave and, from wave 5, sometimes an emerald; never the gear they spawn with.
  Those that burn in daylight spawn with a leather helmet.
- **Siege AI**: lured mobs go for nearby players first, then dig through walls and build ramps toward the core.
  Creepers blow up at walls and the core, skeletons shoot it, endermen lift blocks away, pillagers build ladders and
  bridges, vindicators (wave 4+) chop wood fast, witches (wave 7+) support other mobs and potion the core, and
  ravagers (wave 15+) ram through.
- **Datapack config**: `data/basedefense/ward_core/waves.json`, reward loot tables, and the
  `ward_core_mob_proof`, `ward_core_enderman_proof` and `ward_core_ignored` tags.
- **Commands** (cheats needed): `/basedefense debug`, `/basedefense layout ...` to save and restore builds, and
  `/basedefense fort ...` for ready-made test forts.
