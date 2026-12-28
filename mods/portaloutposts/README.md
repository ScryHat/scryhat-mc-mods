# Portal Outposts (`portaloutposts`)

Repaired ruined portals lead to a hostile piglin outpost in the Nether.

- **Source code:** <https://github.com/ScryHat/portal-outposts>
- **Loaders:** Fabric and NeoForge (one jar per loader)
- **Side:** on Fabric, needed on both the server and every client; on NeoForge, only on the server

## Downloads

| Minecraft | Mod version | Fabric | NeoForge | Changes |
|---|---|---|---|---|
| 26.4 | 0.3.2 (latest) | [jar](26.4/portaloutposts_26.4_fabric_0.3.2.jar) | [jar](26.4/portaloutposts_26.4_neoforge_0.3.2.jar) | [26.4/](26.4/README.md) |
| 26.3 | 0.3.2 (latest) | [jar](26.3/portaloutposts_26.3_fabric_0.3.2.jar) | [jar](26.3/portaloutposts_26.3_neoforge_0.3.2.jar) | [26.3/](26.3/README.md) |
| 26.2 | 0.3.2 (latest) | [jar](26.2/portaloutposts_26.2_fabric_0.3.2.jar) | [jar](26.2/portaloutposts_26.2_neoforge_0.3.2.jar) | [26.2/](26.2/README.md) |
| 26.1 | 0.3.2 (latest) | [jar](26.1/portaloutposts_26.1_fabric_0.3.2.jar) | [jar](26.1/portaloutposts_26.1_neoforge_0.3.2.jar) | [26.1/](26.1/README.md) |
| 26.4.1 | 0.3.1 | [jar](26.4.1/portaloutposts_26.4.1_fabric_0.3.1.jar) | [jar](26.4.1/portaloutposts_26.4.1_neoforge_0.3.1.jar) | [26.4.1/](26.4.1/README.md) |
| 26.4.1 | 0.3.0 | [jar](26.4.1/portaloutposts_26.4.1_fabric_0.3.0.jar) | [jar](26.4.1/portaloutposts_26.4.1_neoforge_0.3.0.jar) | [26.4.1/](26.4.1/README.md) |
| 26.4.1 | 0.2.0 | [jar](26.4.1/portaloutposts_26.4.1_fabric_0.2.0.jar) | [jar](26.4.1/portaloutposts_26.4.1_neoforge_0.2.0.jar) | [26.4.1/](26.4.1/README.md) |
| 26.4.1 | 0.1.0 | [jar](26.4.1/portaloutposts_26.4.1_fabric_0.1.0.jar) | [jar](26.4.1/portaloutposts_26.4.1_neoforge_0.1.0.jar) | [26.4.1/](26.4.1/README.md) |

Each Minecraft version's folder lists the loader, Fabric API and Java versions its jars need, and the changelog for
the releases in it. For how to install, see the [installation guide](../../README.md#fabric-or-neoforge).

## What it does
Repair a ruined portal in the Overworld, light it and step through: on the other side, piglins may have built an outpost
around your way home. It can be anything from some rubble with a single guard to a citadel with 22 of them.

- **24 outposts on 10 levels:** camps, watchposts, a ring fort, a hoglin pen, a ziggurat and more. Which one you get is
  random. If a big one doesn't fit the terrain, a smaller one is built.
- **Guards:** gold armor calms the piglins, but not the brutes that join them from level 4. They hold still for the
  first 4 seconds after you arrive, unless you attack, and they don't follow you home through the portal.
- **Loot:** outposts from level 3 up have chests, with better loot in the bigger ones.
- **It gets harder over time:** by default there are no outposts for the first five days, and the biggest ones can show
  up from day 100. Three other [modes](https://github.com/ScryHat/portal-outposts#modes) change that.
- **Yours to adjust:** game rules set the mode, the highest level and the pace, and a config file sets the guards,
  chests and loot of each design.

Only new portals get an outpost, and only on natural Nether ground, so your builds and the fortresses are safe.

### Modes
The mode decides the highest level a new portal can get. Set it with `/gamerule portaloutposts:mode <number>`:

| Mode | | Highest level |
|---|---|---|
| `1` | World age (default) | No outposts until day 5. Then level 1, rising evenly to 10 on day 100. |
| `2` | Distance | One level per 500 blocks between the ruined portal and the world spawn, up to 10 from 5,000 blocks. |
| `3` | Outposts found | 1 for your first outpost, and one more for each you find. Every player has their own count. |
| `4` | Chaos | 10 from the start. |

### Chances
Each new portal gets a random design up to that highest level, or sometimes none. Bigger ones are a bit less likely,
except in chaos mode, where every design has the same chance:

| Highest level | Just the portal | Levels 1–3 | Levels 4–6 | Levels 7–10 |
|---|---|---|---|---|
| 1 (day 5 in mode 1) | 50% | 50% | | |
| 3 (day 30) | 10% | 90% | | |
| 5 (day 50) | 6% | 56% | 38% | |
| 10 (day 100) | 5% | 45% | 37.5% | 12.5% |
| Chaos | 4% | 36% | 40% | 20% |

At level 10, that makes a citadel 2.5% of new portals, or 4% in chaos mode. These are the chances before checking the
terrain, so in practice small ones are a bit more common.

### Commands
The mod is controlled with game rules. Changing them needs cheats or operator rights, and only affects new portals.

| Command | Default | |
|---|---|---|
| `/gamerule portaloutposts:mode` | `1` | The mode, from `1` to `4`. |
| `/gamerule portaloutposts:max_level` | `10` | The highest level in any mode. `0` turns outposts off. |
| `/gamerule portaloutposts:days_to_max_level` | `100` | Mode 1: the day level 10 is added. The first 5% of that time has no outposts. |
| `/gamerule portaloutposts:blocks_per_level` | `500` | Mode 2: how many blocks further away each level starts. |
| `/gamerule portaloutposts:ruined_portals_only` | `true` | `false` lets any portal lit in the Overworld lead to an outpost. |

Add a value to change a rule, such as `/gamerule portaloutposts:max_level 6`, or leave it out to see the current one.

### Optional mods
It goes well with two other mods: [Travel](https://github.com/ScryHat/travel) makes ruined
portals the only ones that can be lit by default, and with
[Lockbox](https://github.com/ScryHat/scryhat-mc-mods/tree/main/mods/lockbox) some of the chests are locked.

The [full README](https://github.com/ScryHat/portal-outposts#what-it-changes) has every design, game rule and setting.
