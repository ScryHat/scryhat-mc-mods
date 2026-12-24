# Resource packs

[Browse resource packs by Minecraft version](https://mcmods.scryhat.com/?type=resourcepacks).
Resource packs change client visuals or sounds. They don't require Fabric or NeoForge.

1. Choose your Minecraft: Java Edition version and download the pack ZIP. If you
   downloaded several packs together, extract the outer bundle only.
2. In **Options → Resource Packs → Open Pack Folder**, put each ZIP directly in the
   instance's `resourcepacks/` folder. Do this on each client that needs the pack.
3. Move the pack from **Available** to **Selected** and click **Done**. If another
   pack overrides the same assets, move this one higher in the selected list.

To update, disable the old pack, replace its ZIP and enable the new version.
To remove it, move it back to **Available**, click **Done**, then delete its ZIP.

## Publishing

Use `resourcepacks/<id>/<mc>/<id>_<mc>_<version>.zip` with `pack.mcmeta` and `assets/`
at the archive root. Use `"side": "client"` in `<id>/pack.json`.
See [pack metadata and release notes](../README.md#adding-a-pack-release).
