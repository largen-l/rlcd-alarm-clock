#!/usr/bin/env python3
"""Download the open fonts the looks use into fonts/, from npm packages.

Needs npm, and: pip install fonttools brotli pillow numpy
"""
import pathlib
import subprocess
import tempfile

from fontTools.ttLib import TTFont

FONTS = """
alfa-slab-one-400 anton-400 barlow-condensed-500 barlow-condensed-700 bebas-neue-400 bungee-400
caveat-700 cinzel-700 cinzel-900 courier-prime-700 dm-serif-display-400 doto-900 fraunces-600
fraunces-900 fredoka-300 fredoka-700 inter-400 inter-700 inter-900 jetbrains-mono-700
jetbrains-mono-800 libre-barcode-39-400 limelight-400 michroma-400 monoton-400 nunito-600 nunito-800
nunito-900 orbitron-700 orbitron-900 oswald-500 oswald-700 pacifico-400 pixelify-sans-700
playfair-display-700 playfair-display-900 poiret-one-400 press-start-2p-400 righteous-400
rubik-mono-one-400 shrikhand-400 silkscreen-700 space-grotesk-500 space-grotesk-700
special-elite-400 stardos-stencil-700 syne-700 syne-800 ultra-400 unbounded-700 unbounded-900
unifrakturcook-700 vt323-400
""".split()
OTHERS = {
    "dseg7-classic-700.ttf": ("dseg@0.46.0", "dseg/fonts/DSEG7-Classic/DSEG7Classic-Bold.ttf"),
    "mdi.ttf": ("@mdi/font@7.4.47", "@mdi/font/fonts/materialdesignicons-webfont.ttf"),
}

out = pathlib.Path(__file__).parent / "fonts"
out.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    families = sorted({f"@fontsource/{name.rsplit('-', 1)[0]}" for name in FONTS})
    subprocess.run(["npm", "init", "-y"], cwd=tmp, check=True, stdout=subprocess.DEVNULL)
    subprocess.run(["npm", "install", "--no-audit", "--no-fund", *families, *(p for p, _ in OTHERS.values())], cwd=tmp, check=True)
    modules = pathlib.Path(tmp) / "node_modules"
    for name in FONTS:
        family, weight = name.rsplit("-", 1)
        font = TTFont(modules / "@fontsource" / family / "files" / f"{family}-latin-{weight}-normal.woff2")
        font.flavor = None
        font.save(out / f"{name}.ttf")
    for name, (_, path) in OTHERS.items():
        (out / name).write_bytes((modules / path).read_bytes())
print(len(FONTS) + len(OTHERS), "fonts ready")
