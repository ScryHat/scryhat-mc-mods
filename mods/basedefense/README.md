# Base Defense (`basedefense`)

Craft and power a Ward Core to pull waves of mobs at your base; hold out to bank rewards.

- **Source code:** <https://github.com/ScryHat/mc-base-defense>
- **Loaders:** Fabric and NeoForge (one jar per loader)
- **Side:** needed on both the server and every client

## Downloads

| Minecraft | Mod version | Fabric | NeoForge | Changes |
|---|---|---|---|---|
| 26.4 | 0.2.2 (latest) | [jar](26.4/basedefense_26.4_fabric_0.2.2.jar) | [jar](26.4/basedefense_26.4_neoforge_0.2.2.jar) | [26.4/](26.4/README.md) |
| 26.3 | 0.2.2 (latest) | [jar](26.3/basedefense_26.3_fabric_0.2.2.jar) | [jar](26.3/basedefense_26.3_neoforge_0.2.2.jar) | [26.3/](26.3/README.md) |
| 26.2 | 0.2.2 (latest) | [jar](26.2/basedefense_26.2_fabric_0.2.2.jar) | [jar](26.2/basedefense_26.2_neoforge_0.2.2.jar) | [26.2/](26.2/README.md) |
| 26.1 | 0.2.2 (latest) | [jar](26.1/basedefense_26.1_fabric_0.2.2.jar) | [jar](26.1/basedefense_26.1_neoforge_0.2.2.jar) | [26.1/](26.1/README.md) |
| 26.4 | 0.2.1 | [jar](26.4/basedefense_26.4_fabric_0.2.1.jar) | [jar](26.4/basedefense_26.4_neoforge_0.2.1.jar) | [26.4/](26.4/README.md) |
| 26.2 | 0.2.1 | [jar](26.2/basedefense_26.2_fabric_0.2.1.jar) | [jar](26.2/basedefense_26.2_neoforge_0.2.1.jar) | [26.2/](26.2/README.md) |
| 26.4.1 | 0.2.0 | [jar](26.4.1/basedefense_26.4.1_fabric_0.2.0.jar) | [jar](26.4.1/basedefense_26.4.1_neoforge_0.2.0.jar) | [26.4.1/](26.4.1/README.md) |
| 26.2 | 0.2.0 | [jar](26.2/basedefense_26.2_fabric_0.2.0.jar) | [jar](26.2/basedefense_26.2_neoforge_0.2.0.jar) | [26.2/](26.2/README.md) |
| 26.4 | 0.1.0 | [jar](26.4/basedefense_26.4_fabric_0.1.0.jar) | none | [26.4/](26.4/README.md) |

Each Minecraft version's folder lists the loader, Fabric API and Java versions its jars need, and the changelog for
the releases in it. For how to install, see the [installation guide](../../README.md#fabric-or-neoforge).

## What it does

### The Ward Core
Crafted from amethyst shards, emeralds, gold ingots and an ominous bottle:
```
A E A    A = amethyst shard, E = emerald
G O G    G = gold ingot, O = ominous bottle
A E A
```
Place it under open sky and right-click it with fuel (sneak to add the whole stack). Fuel is counted in
waves: redstone 1, amethyst shard 2, emerald 5, ominous bottle 10 (a run fueled with an ominous bottle
starts at wave 5). It holds up to 50. Waves come on a timer, each using up one wave of fuel; once the fuel
is gone the last wave still has its full time, and then the run is over. A boss bar shows the wave number and
the countdown to the next wave.

### Rewards
Each wave the core holds out through banks rewards, better as the run goes on, with milestones at waves
5, 10, 15, 20 and so on. Players nearby see the bank on the sidebar. It is paid out on top of the core when
the run ends, or early if you sneak-right-click the core with an empty hand (fuel left over stays; do it
again to start a new run). **If a mob strikes the core, the bank and the fuel are both lost.**

Wave mobs are worth more the later they come: each drops extra experience by its wave, and from wave 5
some drop an emerald (more often later on), however they die. They never drop the gear they spawn with.

### The mobs
Waves grow as the run goes on and mix in more mob types. Lured mobs go for nearby players first, then
head for the core, digging through walls and building ramps up or down to reach it. Each type has its own way in:
- **Creepers** blow up at any wall, even mob-proof ones; a blast that reaches the core knocks it out.
- **Skeletons** shoot a core they can see.
- **Endermen** lift blocks out of their way, mob-proof ones included.
- **Pillagers** build ladders up walls and planks across gaps.
- **Vindicators** (from wave 4) chop through wood four times as fast as other mobs dig.
- **Witches** (from wave 7) throw helpful potions at the other mobs, and harmful ones at a core they can see
  within 10 blocks; a direct hit knocks it out.
- **Ravagers** (from wave 15, rarely) act as battering rams.

### Configuring
Wave timing, size, spawn ring, mob list, fuel and rewards come from a datapack file,
`data/basedefense/ward_core/waves.json`; reward loot tables are in `data/basedefense/loot_table/ward_core/`.
Which blocks mobs can't dig through is set by the block tags `basedefense:ward_core_mob_proof` and
`basedefense:ward_core_enderman_proof` (empty by default). Override any of them with a datapack and `/reload`.
The [source repo's README](https://github.com/ScryHat/mc-base-defense#configuring-waves) has the details, plus
the debug and test-fort commands (`/basedefense ...`, cheats needed).
