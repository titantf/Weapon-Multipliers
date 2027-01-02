<p align="center"><a href="https://titan.tf"><img src=".github/banner.webp" alt="Weapon Multipliers: the Direct Hit rocket launcher multiplied, with its x100 stats of +2500% damage, +1600% projectile speed and -99% explosion radius" width="100%"></a></p>

# Weapon Multipliers

The x100, x1000 and x-1 weapon modes from titan.tf, as SourceMod plugins for Team Fortress 2. Each mode takes every weapon's stat changes and multiplies them: a +20% damage bonus becomes +2,000% on x100 and +20,000% on x1000. x-1 flips them, so upsides turn into downsides and downsides into upsides.

x100 is titan.tf's own version, made by titan.tf and not a fork of another plugin. x-1 runs on the upstream [TF2x10](https://github.com/50DKP/TF2x10) plugin. The weapon configs are the ones titan.tf runs. See [CHANGELOG.md](CHANGELOG.md) for weapon changes.

## Modes

| Mode | Plugin | Weapon config | Notes |
| --- | --- | --- | --- |
| x100 | `tf2x100.smx` | `configs/x100.default.txt` | Every stat change x100. |
| x1000 safe | `tf2x1000.smx` | `configs/x1000.default.txt` | The x1000 titan.tf ran. Some stats stay lower than a true x1000 so busy maps stay under the Source entity limit, for example 78 extra stickybombs instead of 7,800. |
| x1000 pure | `tf2x1000.smx` | `configs/x1000.default.txt` | The same weapons with those limits lifted: 251 stats move to their full x1000 value. This mode can hit the entity limit and crash the server on busy maps. |
| x-1 | `tf2x10.smx` | `configs/x10.default.txt` | Every stat change flipped. Runs on the x10 plugin with its own config. |

x1000 safe and x1000 pure use the same plugin and file names, so a server runs one of them at a time.

The x1000 plugin also changes what no weapon stat can: bleed damage, health per head of the swords, stomps, healing from fire and the Amputator's taunt. The full list with the numbers is at the top of `scripting/tf2x1000/rework.sp`.

## Install

You need a TF2 dedicated server with:

- [SourceMod](https://www.sourcemod.net/) 1.11 or newer
- the [TF2Items](https://github.com/asherkin/TF2Items) extension
- the [TF2Attributes](https://github.com/FlaminSarge/tf2attributes) plugin

Then:

1. Download the zip for your mode from the [latest release](../../releases/latest): `x100.zip`, `x1000-safe.zip`, `x1000-pure.zip` or `x-1.zip`. Every push to `main` builds them fresh.
2. Unzip it into the server's `tf/` folder. It adds:
   - `addons/sourcemod/plugins/tf2x<N>.smx`
   - `addons/sourcemod/configs/x<N>.default.txt`
   - `addons/sourcemod/gamedata/tf2items.randomizer.txt`
   - `cfg/sourcemod/plugin.tf2x<N>.cfg`
3. Change the map or restart the server.

To build it yourself, compile the files in `scripting/` with `spcomp`, adding `scripting/include` to the include path.

## Settings

Set these in `cfg/sourcemod/plugin.tf2x<N>.cfg`. `<N>` is 10, 100 or 1000 after the plugin's name. The defaults below are the x1000 ones.

| Cvar | Default | What it does |
| --- | --- | --- |
| `tf2x<N>_enabled` | `1` | Turns the mode on or off. |
| `tf2x<N>_gamedesc` | `1` | Shows the mode in the server browser's game column. |
| `tf2x<N>_includebots` | `0` | Gives bots the multiplied weapons too. |
| `tf2x<N>_healthcap` | `210000` | Highest health a player can reach. `-1` removes the cap. |
| `tf2x<N>_crits_diamondback` | `1000` | Crits after a sap with the Diamondback. |
| `tf2x<N>_crits_fj` | `1000` | Crits after a Frontier Justice kill. Half for assists. |
| `tf2x<N>_crits_manmelter` | `1000` | Crits after the Manmelter puts out a teammate. |
| `tf2x<N>_headscaling` | `1` | Players' heads grow with each head taken by a decapitation weapon such as the Eyelander. |
| `tf2x<N>_headscalingcap` | `600.0` | Where head growth stops. `6.0` is 24 heads. |
| `tf2x<N>_zatoichi_sheath_threshold` | `50000` | Health needed to sheathe the Half-Zatoichi. |
| `tf2x<N>_autoupdate` | `0` | Updater support. Leave it off: this repo has no update feed. |

Admin commands:

- `sm_tf2x<N>_enable` and `sm_tf2x<N>_disable` turn the mode on and off.
- `sm_tf2x<N>_recache` reloads the weapon config.
- `sm_tf2x<N>_setmod <name>` loads `configs/x<N>.<name>.txt` on top of the default config, and `sm_tf2x<N>_getmod` shows which one is loaded.

Weapon stats live in the weapon config. Each block is a weapon class or an item index, with attribute names from TF2's `items_game.txt`.

## How x1000 pure is made

`tools/make_pure.py` writes the pure config from the safe one. For each upside stat the x10 config sets, it takes the x10 change a further 100 times, the same linear method TF2x10 uses, and keeps it when it is stronger than the safe value. Downsides, on/off flags, item ids and particles stay as they are. A safe line whose comment holds `[keep]` is a deliberate balance choice, and pure copies it as it is.

```sh
python3 tools/make_pure.py items_game.txt x10.default.txt modes/x1000-safe/configs/x1000.default.txt modes/x1000-pure/configs/x1000.default.txt --report
```

`items_game.txt` comes from the TF2 game files, and `x10.default.txt` from TF2x10.

## Credits

Everybody who helped is in [CONTRIBUTORS.md](CONTRIBUTORS.md).

- **x100** is titan.tf's own version, by [titan.tf](https://titan.tf).
- **TF2x10** by the 50DKP team: Wliu, original developers Isatis and InvisGhost, configs by Mr. Blue and Ultimario. Used for the x-1 mode. [github.com/50DKP/TF2x10](https://github.com/50DKP/TF2x10)
- **TF2Items** by AzuiSleet and Asher Baker (asherkin), GPLv3. Its include is in `scripting/include/tf2items.inc`.
- **TF2Attributes** by FlaminSarge. Its include is in `scripting/include/tf2attributes.inc`.
- **Updater** by GoD-Tony. Its include is in `scripting/include/updater.inc`.
- The x100, x1000 and x-1 configs and the pure x1000 tool are by [titan.tf](https://titan.tf).
- **Community weapon rework** suggestions and the weapon strength list by Jun, Lecubon and davidturner122: [Suggestions](Suggestions) and [Weapon-Strength.md](Weapon-Strength.md).
- **Banner**: the Direct Hit icon is Valve's Team Fortress 2 art, from the [Official TF2 Wiki](https://wiki.teamfortress.com). The numbers on its card come from `modes/x100/configs/x100.default.txt`.

## Licence

GPLv3, see [LICENSE](LICENSE). SourceMod plugins are distributed under the GPLv3, and the third-party code above keeps its authors' credit.
