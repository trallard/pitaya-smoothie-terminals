<div align="center">
 <img alt="Pitaya Smoothie" src="https://github.com/trallard/pitaya_smoothie/blob/main/images/logos/wording.png?raw=true" width="400" />
</div>

# Pitaya Smoothie for terminals

Five bold, purple-based colour themes for iTerm2, Ghostty, Warp, Windows Terminal and Alacritty.
They use the same colours as the [Pitaya Smoothie VS Code themes](https://github.com/trallard/pitaya_smoothie),
so your editor and terminal match, with enough contrast to stay easy to read.

- **Five themes.** Dark, soft dark, light and two high contrast options.
- **Five terminals.** Every theme is available for every terminal.
- **Readable.** Text colours meet the WCAG AA contrast ratio (4.5:1) on the theme's background, and AAA (7:1) in the high contrast themes.[^contrast]
- **One small file.** Each theme is a single file under 10 KB, with nothing else to install.

For example, in Ghostty:

```sh
mkdir -p ~/.config/ghostty/themes
curl -fL -o ~/.config/ghostty/themes/pitaya-smoothie \
  https://github.com/trallard/pitaya-smoothie-terminals/releases/latest/download/pitaya-smoothie
# Then add this line to your Ghostty config:
#   theme = pitaya-smoothie
```

**Install it in:** [iTerm2](#iterm2) · [Ghostty](#ghostty) · [Warp](#warp) · [Windows Terminal](#windows-terminal) · [Alacritty](#alacritty)

**More:** [Themes](#-themes) · [Screenshots](#-screenshots) · [Contributing](#-contributing) · [Other apps](#-pitaya-smoothie-in-other-places)

[^contrast]: Measured from the pinned palette for the foreground and the ANSI colours, except ANSI black, which is a background shade in these themes.

---

## 🍧 Themes

| Theme                  | Style         | Best for                                              | File name            |
| ---------------------- | ------------- | ----------------------------------------------------- | -------------------- |
| **Pitaya smoothie**    | Dark          | The original, with vibrant colours                    | `pitaya-smoothie`    |
| **Pitaya sorbet**      | Soft dark     | A lighter background and softer colours               | `pitaya-sorbet`      |
| **Pitaya milkshake**   | Light         | Bright rooms, or if you prefer light themes           | `pitaya-milkshake`   |
| **Pitaya neon**        | High contrast | Maximum contrast                                      | `pitaya-neon`        |
| **Pitaya neon spring** | High contrast | Maximum contrast, with a green cursor instead of pink | `pitaya-neon-spring` |

The [colour reference](https://github.com/trallard/pitaya_smoothie/blob/main/docs/COLOURS.md) lists every colour with its hex, RGB and OKLCH values.
The themes are inspired by [Ultra Violet, the Pantone colour of the year 2018](https://www.pantone.com/articles/color-of-the-year/color-of-the-year-2018), and the Outrun aesthetic.

## 📦 Installation

The steps below use Pitaya smoothie. For another theme, swap in its file name from the [table above](#-themes).

Download the themes from the [latest release](https://github.com/trallard/pitaya-smoothie-terminals/releases/latest),
**not from `main`**, which can change between releases.
Each release has every theme file on its own, a zip for each terminal and a zip with everything.

### iTerm2

1. Download a theme from the latest release, for example [`pitaya-smoothie.itermcolors`](https://github.com/trallard/pitaya-smoothie-terminals/releases/latest/download/pitaya-smoothie.itermcolors).
2. Press <kbd>Cmd</kbd> + <kbd>,</kbd> to open the settings.
3. Go to **Profiles** → [your profile] → **Colors**.
4. Choose **Import…** from the **Color Presets…** drop-down and pick the file.
5. Choose `pitaya-smoothie` from the **Color Presets…** drop-down.

### Ghostty

1. Download a theme from the latest release to the `themes/` folder
   of your Ghostty configuration directory, usually `~/.config/ghostty/themes/`:

   ```sh
   mkdir -p ~/.config/ghostty/themes
   curl -fL -o ~/.config/ghostty/themes/pitaya-smoothie \
     https://github.com/trallard/pitaya-smoothie-terminals/releases/latest/download/pitaya-smoothie
   ```

2. Add it to your Ghostty config, then reload the config or restart Ghostty:

   ```ini
   theme = pitaya-smoothie
   ```

### Warp

1. Download a `.yaml` theme from the latest release to your Warp themes folder:
   - macOS: `~/.warp/themes/`
   - Linux: `${XDG_DATA_HOME:-$HOME/.local/share}/warp-terminal/themes/`
   - Windows: `%APPDATA%\warp\Warp\data\themes\`
2. Open **Settings** → **Appearance** → **Themes** and choose the theme.
   Warp can take a few minutes to find a new themes folder: restart Warp if the
   theme does not show up.

### Windows Terminal

1. Open the settings with <kbd>Ctrl</kbd> + <kbd>,</kbd> and click **Open JSON file**.
2. Paste the contents of a `.json` theme from the latest release
   into the `schemes` list.
3. Set the colour scheme in your profile, either in the settings or in the JSON:

   ```json
   "colorScheme": "Pitaya smoothie"
   ```

   Use the `name` from the theme file, which for some themes is longer than the
   file name, for example `Pitaya sorbet (Soft dark)`.

### Alacritty

1. Download a `.toml` theme from the latest release to a `themes/` folder
   next to your `alacritty.toml` configuration file.
   The config file is usually `~/.config/alacritty/alacritty.toml`:
   [Alacritty's README](https://github.com/alacritty/alacritty#configuration) lists the other locations.
2. Import the theme in your `alacritty.toml` configuration file:

   ```toml
   [general]
   import = ["~/.config/alacritty/themes/pitaya-smoothie.toml"]
   ```

### Direct links and pinned versions

The newest version of any theme file is always at:

```text
https://github.com/trallard/pitaya-smoothie-terminals/releases/latest/download/<file name>
```

To pin a version, replace `latest/download` with `download/v2.0.0`.

## 📸 Screenshots

### Pitaya smoothie

![Pitaya smoothie: a terminal with a dark purple background and a pink cursor, showing git status, a directory listing and test results, then every ANSI colour as text and as a background](./assets/screenshots/pitaya-smoothie.png)

### Pitaya sorbet

![Pitaya sorbet: a terminal with a softer purple background and a pink cursor, showing git status, a directory listing and test results, then every ANSI colour as text and as a background](./assets/screenshots/pitaya-sorbet.png)

### Pitaya milkshake

![Pitaya milkshake: a terminal with a pale lilac background and a dark pink cursor, showing git status, a directory listing and test results, then every ANSI colour as text and as a background](./assets/screenshots/pitaya-milkshake.png)

### Pitaya neon

![Pitaya neon: a terminal with a near-black background and a pink cursor, showing git status, a directory listing and test results, then every ANSI colour as text and as a background](./assets/screenshots/pitaya-neon.png)

### Pitaya neon spring

![Pitaya neon spring: a terminal with a near-black background and a green cursor, showing git status, a directory listing and test results, then every ANSI colour as text and as a background](./assets/screenshots/pitaya-neon-spring.png)

The screenshots are taken with [VHS](https://github.com/charmbracelet/vhs): see [how to update them](./CONTRIBUTING.md#update-the-screenshots).

## 💜 Contributing

Everyone is welcome and encouraged to collaborate.
The [contributing guidelines](./CONTRIBUTING.md) explain how to get started, and everyone should follow the [code of conduct](./CODE_OF_CONDUCT.md).

**Don't edit the theme files by hand:** they are generated from the main Pitaya Smoothie palette.
See [how to change the colours](./CONTRIBUTING.md#change-the-colours) and [how to release](./CONTRIBUTING.md#release-a-new-version).

## 🌍 Pitaya Smoothie in other places

- **VS Code:** [Marketplace](https://marketplace.visualstudio.com/items?itemName=trallard.pitaya-smoothie&WT.mc_id=academic-0000-taallard) or [source](https://github.com/trallard/pitaya_smoothie).
- **Zed:** [pitaya-smoothie-zed](https://github.com/trallard/pitaya-smoothie-zed).

## 📄 Licence

[BSD 3-Clause](./LICENSE) ⓒ [Tania Allard](https://bitsandchips.me/).

The logo font is Attractype Reborn from [Garisman Studio](https://befonts.com/designer/garisman-studio).
