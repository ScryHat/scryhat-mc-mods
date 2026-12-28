# Travel (`travel`)

Reworks how players travel, with a game rule for each change.

- **Source code:** <https://github.com/ScryHat/travel>
- **Loaders:** Fabric and NeoForge (one jar per loader)
- **Side:** needed on both the server and every client

## Downloads

| Minecraft | Mod version | Fabric | NeoForge | Changes |
|---|---|---|---|---|
| 26.4 | 0.2.3 (latest) | [jar](26.4/travel_26.4_fabric_0.2.3.jar) | [jar](26.4/travel_26.4_neoforge_0.2.3.jar) | [26.4/](26.4/README.md) |
| 26.3 | 0.2.3 (latest) | [jar](26.3/travel_26.3_fabric_0.2.3.jar) | [jar](26.3/travel_26.3_neoforge_0.2.3.jar) | [26.3/](26.3/README.md) |
| 26.2 | 0.2.3 (latest) | [jar](26.2/travel_26.2_fabric_0.2.3.jar) | [jar](26.2/travel_26.2_neoforge_0.2.3.jar) | [26.2/](26.2/README.md) |
| 26.1 | 0.2.3 (latest) | [jar](26.1/travel_26.1_fabric_0.2.3.jar) | [jar](26.1/travel_26.1_neoforge_0.2.3.jar) | [26.1/](26.1/README.md) |
| 26.4 | 0.2.2 | [jar](26.4/travel_26.4_fabric_0.2.2.jar) | [jar](26.4/travel_26.4_neoforge_0.2.2.jar) | [26.4/](26.4/README.md) |
| 26.2 | 0.2.2 | [jar](26.2/travel_26.2_fabric_0.2.2.jar) | [jar](26.2/travel_26.2_neoforge_0.2.2.jar) | [26.2/](26.2/README.md) |
| 26.4 | 0.2.1 | [jar](26.4/travel_26.4_fabric_0.2.1.jar) | [jar](26.4/travel_26.4_neoforge_0.2.1.jar) | [26.4/](26.4/README.md) |
| 26.4.1 | 0.2.0 | [jar](26.4.1/travel_26.4.1_fabric_0.2.0.jar) | [jar](26.4.1/travel_26.4.1_neoforge_0.2.0.jar) | [26.4.1/](26.4.1/README.md) |

Each Minecraft version's folder lists the loader, Fabric API and Java versions its jars need, and the changelog for
the releases in it. For how to install, see the [installation guide](../../README.md#fabric-or-neoforge).

## What it does

Makes getting around the world matter again: no rocket-powered Elytra, and no Nether portals wherever you like.
Every restriction is a game rule, so each world can choose its own.

### Elytra
Firework rockets don't boost Elytra flight. Using one while gliding does nothing, and it isn't used up. Riptide
tridents and wind charges still work, but can be turned off too.

### Nether portals
- **Only ruined portals can be lit.** Find one in the Overworld or the Nether and repair its original frame: same
  place, same size, with any crying obsidian replaced. If a complete frame won't light, a message above the hotbar
  hints at why.
- **Lighting one is an event.** The first time each ruined portal opens, it does so with (harmless) lightning, soul
  flames and a burst from the portal.
- **Exits never move.** The game still creates an exit portal on the other side, and from then on the portal always
  leads there. If the exit is destroyed, using the portal rebuilds it in the same place; blocks in the way drop as
  items. Exit portals that go out can be relit where they were.

### Optional mods
Travel works with or without [Icy's Better Horses](https://modrinth.com/mod/icys-better-horses). If you use it, install
it on both the server and every client. It has no NeoForge version for Minecraft 26.2, and on 26.1 it's only listed for 26.1.2.

### Configuring
Set these when creating a world, or later with `/gamerule`:
- `travel:elytra_rockets` (default `false`): firework rockets boost Elytra.
- `travel:elytra_riptide` (default `true`): riptide tridents work while wearing an Elytra.
- `travel:elytra_wind_charges` (default `true`): wind charges can be thrown while gliding.
- `travel:nether_portals_anywhere` (default `false`): Nether portals can be lit anywhere.
- `travel:nether_exits_move` (default `false`): portal exits can change, as in vanilla.
