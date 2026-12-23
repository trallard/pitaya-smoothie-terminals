"""Take the README screenshots of every theme with VHS.

Usage: python scripts/take_screenshots.py [file name ...]

Needs VHS (https://github.com/charmbracelet/vhs) on your PATH. With no
arguments it takes a screenshot of every theme. To take only some, pass
their file names, for example: pitaya-smoothie pitaya-neon.

Each screenshot runs scripts/screenshots/demo.sh in a terminal that uses the
theme's colours from the pinned palette, and is saved to
assets/screenshots/<file name>.png.
"""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from build_terminal_themes import ORDER, PINNED_PALETTE, ROOT, file_name

OUT = ROOT / "assets" / "screenshots"
DEMO = "scripts/screenshots/demo.sh"

TAPE = """\
Output "{gif}"
Set Shell "bash"
Set FontSize 26
Set Width 1400
Set Height 840
Set Padding 32
Set TypingSpeed 0
Set CursorBlink false
Set Theme {theme}
Hide
Type "export PS1='' && clear && bash {demo}"
Enter
Sleep 2s
Show
Sleep 1s
Screenshot "{png}"
"""


def vhs_theme(name, a):
    # VHS takes the same 16 ANSI names as the other themes, plus the
    # background, foreground, selection and cursor.
    theme = {"name": name}
    for n in ORDER:
        theme[n] = a[n]
        theme["bright" + n.capitalize()] = a["bright" + n.capitalize()]
    theme.update(
        background=a["background"],
        foreground=a["foreground"],
        selection=a["selectionBackground"],
        cursor=a["cursor"],
    )
    return json.dumps(theme)


def main():
    if not shutil.which("vhs"):
        sys.exit("VHS is not installed: https://github.com/charmbracelet/vhs#installation")
    wanted = set(sys.argv[1:])
    variants = json.loads(PINNED_PALETTE.read_text())["variants"].values()
    unknown = wanted - {file_name(v["label"]) for v in variants}
    if unknown:
        sys.exit(f"Unknown theme: {', '.join(sorted(unknown))}")

    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for v in variants:
            slug = file_name(v["label"])
            if wanted and slug not in wanted:
                continue
            tape = Path(tmp) / f"{slug}.tape"
            tape.write_text(
                TAPE.format(
                    gif=Path(tmp) / f"{slug}.gif",
                    png=OUT / f"{slug}.png",
                    theme=vhs_theme(v["label"], v["ansi"]),
                    demo=DEMO,
                )
            )
            print(f"Taking {slug}.png")
            # VHS can keep the terminal attached after it finishes,
            # so give it no input and collect its output.
            result = subprocess.run(
                ["vhs", "--quiet", str(tape)],
                cwd=ROOT,
                stdin=subprocess.DEVNULL,
                capture_output=True,
                text=True,
                timeout=120,
            )
            if result.returncode != 0:
                sys.exit(f"VHS failed for {slug}:\n{result.stderr or result.stdout}")


if __name__ == "__main__":
    main()
