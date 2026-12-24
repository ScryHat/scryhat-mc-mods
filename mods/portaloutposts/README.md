# Portal Outposts (`portaloutposts`)

Repaired ruined portals lead to a hostile piglin outpost in the Nether.

- **Source code:** <https://github.com/ScryHat/portal-outposts>
- **Loaders:** Fabric and NeoForge (one jar per loader)
- **Side:** on Fabric, needed on both the server and every client; on NeoForge, only on the server

## Downloads

| Minecraft | Mod version | Fabric | NeoForge | Changes |
|---|---|---|---|---|
| 26.4.1 | 0.3.1 (latest) | [jar](26.4.1/portaloutposts_26.4.1_fabric_0.3.1.jar) | [jar](26.4.1/portaloutposts_26.4.1_neoforge_0.3.1.jar) | [26.4.1/](26.4.1/README.md) |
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
  up from day 100. A game rule changes that to distance from spawn, how many outposts you have found, or pure chaos.
- **Yours to adjust:** game rules set the highest level and the pace, and a config file sets the guards, chests and loot
  of each design.

Only new portals get an outpost, and only on natural Nether ground, so your builds and the fortresses are safe.

It goes well with two optional mods: [Travel Restrictions](https://github.com/ScryHat/travel-restrictions) makes ruined
portals the only ones that can be lit by default, and with
[Lockbox](https://github.com/ScryHat/scryhat-mc-mods/tree/main/mods/lockbox) some of the chests are locked.

The [full README](https://github.com/ScryHat/portal-outposts#what-it-changes) has every design, game rule and setting.
