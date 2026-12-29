# Lockbox for Minecraft 26.1

Install one loader's jar on both the server and every client. Back to [Lockbox](../README.md).

## Downloads and requirements

| Mod version | Fabric | NeoForge | Java |
|---|---|---|---|
| 0.2.3 | [jar](lockbox_26.1_fabric_0.2.3.jar?raw=1) · Fabric Loader 0.18.5+, Fabric API 0.145.1+26.1 or newer for your Minecraft version | [jar](lockbox_26.1_neoforge_0.2.3.jar?raw=1) · NeoForge 26.1.0.19-beta+ | 25+ |
| 0.3.0 | [jar](lockbox_26.1_fabric_0.3.0.jar?raw=1) · Fabric Loader 0.18.5+, Fabric API 0.145.1+26.1 or newer for your Minecraft version | [jar](lockbox_26.1_neoforge_0.3.0.jar?raw=1) · NeoForge 26.1.0.19-beta+ | 25+ |
| 0.3.1 | [jar](lockbox_26.1_fabric_0.3.1.jar?raw=1) · Fabric Loader 0.18.5+, Fabric API 0.145.1+26.1 or newer for your Minecraft version | [jar](lockbox_26.1_neoforge_0.3.1.jar?raw=1) · NeoForge 26.1.0.19-beta+ | 25+ |
| 0.3.2 | [jar](lockbox_26.1_fabric_0.3.2.jar?raw=1) · Fabric Loader 0.18.5+, Fabric API 0.145.1+26.1 or newer for your Minecraft version | [jar](lockbox_26.1_neoforge_0.3.2.jar?raw=1) · NeoForge 26.1.0.19-beta+ | 25+ |

Installation: [Fabric](../../../README.md#installing-a-fabric-mod) or [NeoForge](../../../README.md#installing-a-neoforge-mod).

## Changelog

### 0.3.2 (2026-12-29)
Works on Minecraft 26.1, 26.1.1 and 26.1.2.

- Keeps the pick animation at a steady speed across all difficulties and equipment bonuses in Minecraft and the browser game. Cursor speed and hit timing are unchanged.

### 0.3.1 (2026-12-29)
Works on Minecraft 26.1, 26.1.1 and 26.1.2.

- Shows a skull beside Start when a reward chest's final jam destroys it for everyone. Hover over the skull or Start to see the salvage warning. No extra confirmation is required.
- Adds the optional `RewardLocks.Target.breakOnFailure()` flag. Older clients can still use keys and ordinary locks, but need the update to pick flagged chests.

### 0.3.0 (2026-12-29)
Works on Minecraft 26.1, 26.1.1 and 26.1.2.

- Shortens the five lock timers to 10, 9, 8, 7 and 6 seconds, tightens timing windows and reduces allowed misses. Master needs +2 Chance for one spare miss, but anyone can try.
- Removes streak bonuses. Perfect hits on new pins still grant one second.
- Adds optional reward chest integration with a loot percentage and a flawless bonus. Ordinary chest loot is unchanged. Update both server and clients together.
- Updates the browser game to match the new presets, with pick wear and an attribute toggle for practice.

### 0.2.3 (2026-12-28)
Works on Minecraft 26.1, 26.1.1 and 26.1.2.

- Adds Minecraft Java Edition 26.1 and 26.3, so Lockbox now has the same version for 26.1, 26.2, 26.3 and 26.4. The 26.1 jar also runs on 26.1.1 and 26.1.2. No gameplay changes.
