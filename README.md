# <img src="pack_icon.png" align="right" width="128" alt="NewLand Plugin Icons logo">NewLand Plugin Icons [![Build](https://github.com/newlandpe/plugin-icons-rp/actions/workflows/build.yml/badge.svg)](https://github.com/newlandpe/plugin-icons-rp/actions/workflows/build.yml)

Standalone resource pack with shared 16×16 icons used by PocketMine-MP plugin forms across the NewLand Games network, stored at `textures/newland/icons/<name>.png`; form image paths omit the `.png` suffix, for example `textures/newland/icons/back`.

## Install

Releases include the default pack and a `colored` variant. To use colored icons, replace `newland-plugin-icons.zip` below with `newland-plugin-icons-colored.zip`.

Download the `.mcpack` from a release, and add it to the PocketMine-MP server's `resource_packs/` directory. Add its filename to `resource_packs.yml`:

```yaml
force_resources: true
resource_stack:
  - newland-plugin-icons.zip
```

The archive may be named `.zip` on the server. Set `force_resources` to `true` when players must accept the pack to see the form icons. Alternatively, merge `textures/newland/icons/` into another resource pack already sent by the server.

NewLand Games plugins use these paths as their default button icons and allow changing or clearing each configured icon. An HTTP(S) value selects a URL image where supported.

## Build

GitHub Actions validates and builds the default pack and its style variants on pushes to `main`, pull requests, and manual runs using [bedrock-pack-action](https://github.com/newlandpe/bedrock-pack-action). Pushing a `v*` tag publishes the `.mcpack` and `.zip` files for each variant, along with `SHA256SUMS.txt`, in a GitHub Release.

## Contributing

Contributions are welcome and appreciated! Here's how you can contribute:

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Please make sure to update tests as appropriate and adhere to the existing coding style.

## License

This project is licensed under the CSSM Unlimited License v2.0 (CSSM-ULv2). Please note that this is a custom license. See the [LICENSE](LICENSE) file for details.
