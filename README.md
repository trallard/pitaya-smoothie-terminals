<div align="center">
 <img alt="Logo" src="https://github.com/trallard/pitaya_smoothie/blob/main/images/logos/logo_squared.png?raw=true" width="250" />
</div>
<br>

<div align="center">
 <img alt="Logo" src="https://github.com/trallard/pitaya_smoothie/blob/main/images/logos/wording.png?raw=true" width="400" />
</div>
<br>

![License](https://img.shields.io/badge/License-BSD%203--Clause-gray.svg?colorA=2D2A56&colorB=7A76C2&style=flat.svg)
[![Project Status: Active – The project has reached a stable, usable state and is being actively developed.](https://www.repostatus.org/badges/latest/active.svg)](https://www.repostatus.org/#active)
[![GitHub release](https://img.shields.io/github/release/trallard/pitaya-smoothie-iterm.svg?colorA=2D2A56&colorB=7A76C2&style=flat.svg)](https://github.com/trallard/pitaya-smoothie-iterm/releases/)

<table width='100%' align="center">
 <tr>
 <td align='left' width='100%' colspan='2'>
 <b>Pitaya Smoothie themes for your terminal</b>

 A family of themes with hand-picked & bold colours for iTerm2, Ghostty, Warp, Windows Terminal and Alacritty. The themes are heavily inspired by the <a href="https://www.pantone.com/color-intelligence/color-of-the-year/color-of-the-year-2018">Pantone colour of the year 2018</a> and the Outrun aesthetics.
 </td>
</table>

:sparkles: If you want to install the VS Code theme [visit the VS Code marketplace](https://marketplace.visualstudio.com/items?itemName=trallard.pitaya-smoothie&WT.mc_id=academic-0000-taallard) :sparkles:

## Themes 🍧

There are four themes, with the same colours as the [VS Code themes](https://github.com/trallard/pitaya_smoothie).

| Theme | Best for | File name |
|---|---|---|
| **Pitaya smoothie** | The original: dark with vibrant colours | `pitaya-smoothie` |
| **Pitaya sorbet** (Soft dark) | A lighter background and softer colours | `pitaya-sorbet` |
| **Pitaya milkshake** (Light) | Bright rooms, or if you prefer light themes | `pitaya-milkshake` |
| **Pitaya neon** (High contrast) | Maximum contrast | `pitaya-neon` |

Every colour, with its hex, RGB and OKLCH values, is listed in the [colour reference](https://github.com/trallard/pitaya_smoothie/blob/main/docs/COLOURS.md).

## Installation <img alt="cog" src="https://github.com/trallard/pitaya_smoothie/blob/main/images/icons/settings.png?raw=true" width="50"/>

Download the file for your terminal from the folder with its name, then follow the steps below.
The examples use Pitaya smoothie: swap in the name of the theme you want.

### iTerm2

1. Download a theme from [`iterm2/`](./iterm2), for example [`pitaya-smoothie.itermcolors`](https://raw.githubusercontent.com/trallard/pitaya-smoothie-iterm/main/iterm2/pitaya-smoothie.itermcolors).
2. Press <kbd>Cmd</kbd> + <kbd>,</kbd> to open the settings.
3. Go to **Profiles** → [your profile] → **Colors**.
4. Choose **Import…** from the **Color Presets…** drop-down and pick the file.
5. Choose `pitaya-smoothie` from the **Color Presets…** drop-down.

### Ghostty

1. Copy a theme from [`ghostty/`](./ghostty) to `~/.config/ghostty/themes/`.
2. Add it to your Ghostty config:

   ```ini
   theme = Pitaya smoothie
   ```

### Warp

1. Copy a theme from [`warp/`](./warp) to your Warp themes folder:
   - macOS: `~/.warp/themes/`
   - Linux: `${XDG_DATA_HOME:-$HOME/.local/share}/warp-terminal/themes/`
   - Windows: `%APPDATA%\warp\Warp\data\themes\`
2. Open **Settings** → **Appearance** → **Themes** and choose the theme.
   Warp can take a few minutes to find a new themes folder: restart Warp if the theme does not show up.

### Windows Terminal

1. Open the settings with <kbd>Ctrl</kbd> + <kbd>,</kbd> and click **Open JSON file**.
2. Paste the contents of a theme from [`windows-terminal/`](./windows-terminal) into the `schemes` list.
3. Set the colour scheme in your profile, either in the settings or in the JSON:

   ```json
   "colorScheme": "Pitaya smoothie"
   ```

### Alacritty

1. Copy a theme from [`alacritty/`](./alacritty) to `~/.config/alacritty/themes/`.
2. Import it in `~/.config/alacritty/alacritty.toml`:

   ```toml
   [general]
   import = ["~/.config/alacritty/themes/pitaya-smoothie.toml"]
   ```

## Snapshots <img alt="code" src="https://github.com/trallard/pitaya_smoothie/blob/main/images/icons/code.png" width="50" />

<div align="center">
<img src="./assets/terminal.png" alt='terminal snapshot'/>

<img src="./assets/terminal2.png" alt='terminal colour scheme'/>

</div>

## Contributing <img alt="hands" src="https://github.com/trallard/pitaya_smoothie/blob/main/images/icons/teamwork.png?raw=true" width="50" />

🚧 This project is always a work in progress, and everyone is welcome and encouraged to collaborate in it. 🚧

Everyone should follow our [code of conduct](./CODE_OF_CONDUCT.md) and to check out our [contributing guidelines](CONTRIBUTING.md) for more information on how to get started.

## Pitaya Smoothie in other places <img alt="medal" src="https://github.com/trallard/pitaya_smoothie/blob/main/images/icons/title.png?raw=true" width="50" />

- VS Code theme [https://github.com/trallard/pitaya_smoothie](https://github.com/trallard/pitaya_smoothie)

## License <img alt="documents" src="https://github.com/trallard/pitaya_smoothie/blob/main/images/icons/archives.png?raw=true" width="50" />

**Licensed** as BSD-3 ⓒ [Tania Allard](https://bitsandchips.me/).

## Attributions <img alt="star" src="https://github.com/trallard/pitaya_smoothie/blob/main/images/icons/favorite.png?raw=true" width="50" />

- Icons made by <a href="https://www.flaticon.com/authors/freepik" title="Freepik">Freepik</a> from <a href="https://www.flaticon.com/" title="Flaticon">www.flaticon.com</a> and adapted to match the theme's colours.

- The logo font is Attractype Reborn from [Garisman Studio](https://befonts.com/designer/garisman-studio).
