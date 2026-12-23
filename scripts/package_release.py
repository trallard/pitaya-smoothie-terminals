"""Package the terminal themes as release assets.

Usage: python scripts/package_release.py VERSION [dist-dir]

VERSION is the release tag, for example v2.0.0. The dist directory defaults
to dist/ at the root of this repository. It writes:

- pitaya-smoothie-<terminal>-<VERSION>.zip, one per terminal
- pitaya-smoothie-terminals-<VERSION>.zip, with every terminal
- every theme file on its own, so the README can link to
  releases/latest/download/<file>
- SHA256SUMS for all of the above

Only the standard library is used, and the zips are reproducible: the same
files always give the same bytes.
"""

import hashlib
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TERMINALS = ["iterm2", "windows-terminal", "ghostty", "alacritty", "warp"]
EPOCH = (1980, 1, 1, 0, 0, 0)


def theme_files(terminal):
    return sorted(p for p in (ROOT / terminal).iterdir() if p.is_file())


def write_zip(path, entries):
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zf:
        for arcname, src in entries:
            info = zipfile.ZipInfo(arcname, date_time=EPOCH)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, src.read_bytes())


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    version = sys.argv[1]
    dist = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "dist"
    shutil.rmtree(dist, ignore_errors=True)
    dist.mkdir(parents=True)

    everything = []
    seen = set()
    for terminal in TERMINALS:
        files = theme_files(terminal)
        if not files:
            sys.exit(f"No themes found in {terminal}/")
        prefix = f"pitaya-smoothie-{terminal}-{version}"
        write_zip(dist / f"{prefix}.zip", [(f"{prefix}/{f.name}", f) for f in files])
        everything += [(f"{terminal}/{f.name}", f) for f in files]
        for f in files:
            if f.name in seen:
                sys.exit(f"Two themes are named {f.name}, so they can't be release assets")
            seen.add(f.name)
            shutil.copyfile(f, dist / f.name)

    all_prefix = f"pitaya-smoothie-terminals-{version}"
    write_zip(
        dist / f"{all_prefix}.zip",
        [(f"{all_prefix}/{name}", src) for name, src in everything],
    )

    sums = [
        f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}"
        for p in sorted(dist.iterdir())
    ]
    (dist / "SHA256SUMS").write_text("\n".join(sums) + "\n")
    print(f"Wrote {len(sums)} release assets to {dist}")


if __name__ == "__main__":
    main()
