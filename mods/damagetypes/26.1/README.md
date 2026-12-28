# Damage Types for Minecraft 26.1

Jars in this folder are for **Minecraft: Java Edition 26.1** and its patches. Back to [Damage Types](../README.md).

| Mod version | Fabric | NeoForge |
|---|---|---|
| 0.3.0 | [damagetypes_26.1_fabric_0.3.0.jar](damagetypes_26.1_fabric_0.3.0.jar) | [damagetypes_26.1_neoforge_0.3.0.jar](damagetypes_26.1_neoforge_0.3.0.jar) |
| 0.2.0 | [damagetypes_26.1_fabric_0.2.0.jar](damagetypes_26.1_fabric_0.2.0.jar) | [damagetypes_26.1_neoforge_0.2.0.jar](damagetypes_26.1_neoforge_0.2.0.jar) |
| 0.1.0 | [damagetypes_26.1_fabric_0.1.0.jar](damagetypes_26.1_fabric_0.1.0.jar) | [damagetypes_26.1_neoforge_0.1.0.jar](damagetypes_26.1_neoforge_0.1.0.jar) |

Needed on both the server and every client.

## Requirements

Works on Minecraft 26.1, 26.1.1 and 26.1.2.

### Fabric
| Requirement | Version |
|---|---|
| Fabric Loader | 0.18.5 or newer |
| Fabric API | the build for your Minecraft version, 0.145.1+26.1 or newer |
| Java | 25 or newer (bundled with the official launcher) |

See the [Fabric installation guide](../../../README.md#installing-a-fabric-mod).

### NeoForge
| Requirement | Version |
|---|---|
| NeoForge | 26.1.0.19-beta or newer (any 26.1.x build) |
| Java | 25 or newer (bundled with the official launcher; needed separately to run the NeoForge installer) |

See the [NeoForge installation guide](../../../README.md#installing-a-neoforge-mod).

## Changelog

### 0.3.0 (2026-12-28)
- Poison can stack: the new game rule `damagetypes:max_poison_doses` sets how many poisonings hurt at once, each with its own
  speed and time.
- It is 1 by default, which works as in the base game. Before, a short Poison II made a long Poison I just as strong for all of
  its time. Now Poison I continues when Poison II runs out.
- Areas from other mods can use `Poison.keepPoisoned`, which never stacks. Lingering potions don't either.

### 0.2.0 (2026-12-28)
- Server owners can set how much any mob resists each type of damage, other mods' mobs included, in
  `config/damagetypes/mob_resistances.json`. This can also change what Minecraft gives its mobs, such as a Blaze's immunity
  to fire. Without changes, everything stays as it was.
- `config/damagetypes/default_mob_resistances.json` lists what each mob resists by default.
- Fixed: Powder Snow hurt Blazes, Magma Cubes and Striders twice as much as it does without the mod.

### 0.1.0 (2026-12-28)
First release. A library for other mods: on its own it changes little: only the Poison effect works differently.

- Seven kinds of damage: physical, fire, frost, lightning, arcane, spirit and chaos. All of Minecraft's damage is sorted
  into them, except damage that nothing should resist, such as drowning and the void.
- A resistance attribute for each kind except chaos, which nothing resists, on every mob and player, such as `damagetypes:frost_resistance`.
- Tags to make a whole species weak, resistant or immune to a kind, such as `damagetypes:weak_to/frost`.
- The Poison effect deals chaos damage, and poisoning something again keeps the highest level and longest time. Attributes
  can shorten poison, slow it or block it.
- Hits close together count: this mod's damage isn't swallowed by the half second after another hit, such as a sword's.
- Frost chills: each hit fills a meter by the share of health it took, which slows movement and attacks and drains quickly. A full
  meter freezes the target for 3 seconds, held by icicles. Blazes, Magma Cubes and Striders take double frost damage.
- Lightning deals 50% to 150% of its damage, shocks so that the next hit deals 25% more, and can jump to enemies nearby. A
  game rule lets it jump to anything.
- Spirit damage heals the attacker, and can't take more than they can heal from.
- Attributes change how all of this works for each attacker.
- Burns of any strength. A target has one, and each new one keeps the highest damage and the longest time of the two.
