"""Trace the 176 in-game ability icons (137 px white silhouettes) into crisp SVGs.

The game ships these icons at 137 x 137, which looks soft on the hero page's big
ability cards and on 2x screens. Every icon is a single white shape on transparency,
so its alpha channel traces cleanly: upscale 4x, threshold, trace with potrace.

Usage: python tests/vectorize_ability_icons.py   (needs the `potrace` command)
Writes docs/wiki/art/game/abilities-svg/<hero>/<file>.svg + manifest.json (sha256 of
each SVG and of the PNG it came from). tests/embed_game_art.py prefers these SVGs.
"""
import hashlib, json, re, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
GAME = ROOT / "docs/wiki/art/game"
OUT = GAME / "abilities-svg"
SCALE = 4


def trace(png: Path) -> str:
    im = Image.open(png).convert("RGBA")
    w, h = im.size
    alpha = im.getchannel("A").resize((w * SCALE, h * SCALE), Image.LANCZOS)
    bw = alpha.point(lambda v: 0 if v >= 128 else 255, "1")  # black = shape for potrace
    with tempfile.TemporaryDirectory() as tmp:
        src, dst = Path(tmp) / "in.pbm", Path(tmp) / "out.svg"
        bw.save(src)
        subprocess.run(["potrace", str(src), "-s", "-o", str(dst), "-t", "4", "-a", "1.0", "-O", "0.4", "--flat"], check=True)
        svg = dst.read_text()
    tr = re.search(r'<g transform="([^"]+)"', svg)[1]
    paths = re.findall(r'<path d="([^"]+)"', svg)
    assert paths, png
    d = " ".join(" ".join(p.split()) for p in paths)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w * SCALE} {h * SCALE}" width="{w}" height="{h}">'
            f'<path transform="{tr}" fill="#fff" d="{d}"/></svg>\n')


def main():
    manifest = json.loads((GAME / "manifest.json").read_text(encoding="utf-8"))
    out = []
    for asset in manifest["assets"]:
        if asset["category"] != "ability":
            continue
        png = ROOT / asset["path"]
        rel = png.relative_to(GAME / "abilities").with_suffix(".svg")
        dest = OUT / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        svg = trace(png).encode("utf-8")
        dest.write_bytes(svg)
        out.append({"key": asset["key"], "hero": asset["hero"], "name": asset["name"],
                    "path": dest.relative_to(ROOT).as_posix(), "traced_from": asset["path"],
                    "traced_from_sha256": asset["sha256"], "source": asset["source"], "credit": asset["credit"],
                    "permission_basis": asset["permission_basis"], "method": "alpha x4 Lanczos, threshold 50%, potrace -t 4 -a 1.0 -O 0.4",
                    "bytes": len(svg), "sha256": hashlib.sha256(svg).hexdigest()})
    (OUT / "manifest.json").write_text(json.dumps({"assets": out}, indent=1) + "\n", encoding="utf-8")
    print(len(out), "icons traced,", sum(a["bytes"] for a in out) // 1024, "KB")


if __name__ == "__main__":
    sys.exit(main())
