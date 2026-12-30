#!/usr/bin/env python3
"""Draw every look as a 400 x 300 picture in screens/. Run get_fonts.py first."""
import pathlib
import re

import base
import looks_numbers_analog  # noqa: F401  each import adds its looks to base.R
import looks_words_retro  # noqa: F401
import looks_scenes_info  # noqa: F401

out = pathlib.Path(__file__).parent / "screens"
out.mkdir(exist_ok=True)
for number, (name, category, source, note, draw) in enumerate(base.R, 1):
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    pixels = base.np.array(draw().im) > 127
    base.Image.fromarray((pixels * 255).astype("uint8")).convert("1").save(out / f"{number:02d}-{slug}.png", optimize=True)
print(len(base.R), "looks drawn")
