# NewLand Plugin Icons

Standalone resource pack with the shared 16×16 icons used by Newlandpe PocketMine-MP plugin forms.

The pack contains the shared icons at `textures/newland/icons/<name>.png`. Form image paths omit the `.png` suffix, for example `textures/newland/icons/back`.

## Install

Download the `.mcpack` from a release, or build it locally as described below, and add it to the PocketMine-MP server's `resource_packs/` directory. Add its filename to `resource_packs.yml`:

```yaml
force_resources: true
resource_stack:
  - newland-plugin-icons.zip
```

The archive may be named `.zip` on the server. Set `force_resources` to `true` when players must accept the pack to see the form icons. Alternatively, merge `textures/newland/icons/` into another resource pack already sent by the server.

Newlandpe plugins use these paths as their default button icons and allow changing or clearing each configured icon. An HTTP(S) value selects a URL image where supported.

## Build

Run:

```sh
python3 scripts/validate.py
python3 scripts/build.py
```

The build creates `build/newland-plugin-icons.mcpack`, `build/newland-plugin-icons.zip`, and `build/SHA256SUMS.txt`.

