"""Build the Pitaya Smoothie terminal themes from the main theme's palette.

Usage: python scripts/build_terminal_themes.py [palette.generated.json] [output-dir]

The palette defaults to the copy pinned in palette/palette.generated.json and
the output directory defaults to the root of this repository.

palette.generated.json is written by build.mjs in
https://github.com/trallard/pitaya_smoothie. This script writes iTerm2
(.itermcolors), Windows Terminal (.json), Ghostty (no extension),
Alacritty (.toml) and Warp (.yaml) themes for every variant.
"""

import json
import plistlib
import sys
from pathlib import Path

ORDER = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]


def ansi16(a):
    return [a[n] for n in ORDER] + [a["bright" + n.capitalize()] for n in ORDER]


def rgb(h):
    return [int(h[i : i + 2], 16) / 255 for i in (1, 3, 5)]


def iterm(name, a, v):
    def col(h):
        r, g, b = rgb(h)
        return {
            "Color Space": "sRGB",
            "Red Component": r,
            "Green Component": g,
            "Blue Component": b,
            "Alpha Component": 1.0,
        }

    d = {f"Ansi {i} Color": col(h) for i, h in enumerate(ansi16(a))}
    d.update(
        {
            "Background Color": col(a["background"]),
            "Foreground Color": col(a["foreground"]),
            "Bold Color": col(a["foreground"]),
            "Cursor Color": col(a["cursor"]),
            "Cursor Text Color": col(a["cursorText"]),
            "Selection Color": col(a["selectionBackground"]),
            "Selected Text Color": col(a["selectionForeground"]),
            "Link Color": col(v["accents"]["mediumPurple"]),
        }
    )
    return plistlib.dumps(d)


def windows_terminal(name, a, v):
    wt = {
        "name": name,
        "background": a["background"],
        "foreground": a["foreground"],
        "cursorColor": a["cursor"],
        "selectionBackground": a["selectionBackground"],
    }
    for n in ORDER:
        key = "purple" if n == "magenta" else n
        wt[key] = a[n]
        wt["bright" + key.capitalize()] = a["bright" + n.capitalize()]
    return json.dumps(wt, indent=2) + "\n"


def ghostty(name, a, v):
    lines = [f"# {name}"]
    lines += [f"palette = {i}={h}" for i, h in enumerate(ansi16(a))]
    lines += [
        f"background = {a['background']}",
        f"foreground = {a['foreground']}",
        f"cursor-color = {a['cursor']}",
        f"cursor-text = {a['cursorText']}",
        f"selection-background = {a['selectionBackground']}",
        f"selection-foreground = {a['selectionForeground']}",
    ]
    return "\n".join(lines) + "\n"


def alacritty(name, a, v):
    q = lambda h: f'"{h}"'
    out = [
        f"# {name}",
        "[colors.primary]",
        f"background = {q(a['background'])}",
        f"foreground = {q(a['foreground'])}",
        "",
        "[colors.cursor]",
        f"text = {q(a['cursorText'])}",
        f"cursor = {q(a['cursor'])}",
        "",
        "[colors.selection]",
        f"text = {q(a['selectionForeground'])}",
        f"background = {q(a['selectionBackground'])}",
        "",
        "[colors.normal]",
    ]
    out += [f"{n} = {q(a[n])}" for n in ORDER]
    out += ["", "[colors.bright]"]
    out += [f"{n} = {q(a['bright' + n.capitalize()])}" for n in ORDER]
    return "\n".join(out) + "\n"


def warp(name, a, v):
    q = lambda h: f"'{h}'"
    # Active elements are Topaz, except in high contrast, which uses the
    # variant's accent (Hot Pink, or Spring in Pitaya neon spring) like the
    # VS Code theme.
    hc = v["uiTheme"] == "hc-black"
    accent = v["editor"]["accent"] if hc else v["semantic"]["success"]
    out = [
        f"name: {name}",
        f"accent: {q(accent)}",
        f"cursor: {q(a['cursor'])}",
        f"background: {q(a['background'])}",
        f"foreground: {q(a['foreground'])}",
        f"details: {'lighter' if v['uiTheme'] == 'vs' else 'darker'}",
        "terminal_colors:",
    ]
    for group, prefix in (("normal", ""), ("bright", "bright")):
        out.append(f"  {group}:")
        for n in ORDER:
            key = prefix + n.capitalize() if prefix else n
            out.append(f"    {n}: {q(a[key])}")
    return "\n".join(out) + "\n"


ROOT = Path(__file__).resolve().parent.parent
PINNED_PALETTE = ROOT / "palette" / "palette.generated.json"


def file_name(label):
    # "Pitaya sorbet (Soft dark)" is shown in pickers; files use the slug
    # of the short name: "pitaya-sorbet".
    return label.split(" (")[0].lower().replace(" ", "-")


def main():
    palette = Path(sys.argv[1]) if len(sys.argv) > 1 else PINNED_PALETTE
    tokens = json.loads(palette.read_text())
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT
    for v in tokens["variants"].values():
        name = v["label"]
        slug = file_name(name)
        a = v["ansi"]
        for folder, ext, fn, mode in (
            ("iterm2", ".itermcolors", iterm, "wb"),
            ("windows-terminal", ".json", windows_terminal, "w"),
            ("ghostty", "", ghostty, "w"),
            ("alacritty", ".toml", alacritty, "w"),
            ("warp", ".yaml", warp, "w"),
        ):
            d = out / folder
            d.mkdir(parents=True, exist_ok=True)
            fname = slug + ext
            with open(d / fname, mode) as f:
                f.write(fn(name, a, v))


if __name__ == "__main__":
    main()
