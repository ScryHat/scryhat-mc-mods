# Datapacks

[Browse datapacks by Minecraft version](https://mcmods.scryhat.com/?type=datapacks).
Datapacks change a Java Edition world. They don't require Fabric or NeoForge.

1. Back up the world. Choose its exact Minecraft version and download the pack ZIP.
   If you downloaded several packs together, extract the outer bundle only.
2. For an existing world, choose **Singleplayer → Edit → Open World Folder** and put
   the ZIP in `datapacks/`. For a new world, use **Data Packs** during world creation.
   On a server, use `<level-name>/datapacks/` on the server, not each player's client.
3. Reopen the world or run `/reload` with operator permissions. Use `/datapack list`
   to check that the pack is enabled. Check the pack README for any companion resource pack.

To update, replace the old ZIP rather than keeping both. Before removing a pack, follow
its cleanup instructions and back up the world; removing the ZIP may not undo world changes.

## Publishing

Use `datapacks/<id>/<mc>/<id>_<mc>_<version>.zip` with `pack.mcmeta` and `data/`
at the archive root. Use `"side": "server"` in `<id>/pack.json`.
See [pack metadata and release notes](../README.md#adding-a-pack-release).
