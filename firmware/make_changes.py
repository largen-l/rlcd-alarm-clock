#!/usr/bin/env python3
"""Maintainer tool: write a changes file from an upstream file and an edited full configuration.

It is in the format of `diff -n`: line numbers plus the lines this project adds.
Apart from short lines that moved, it holds none of the upstream file's own lines.

usage: make_changes.py UPSTREAM.yaml EDITED.yaml [changes.rcs or changes-simple.rcs] [changes.rcs or changes-simple.rcs]
"""
import difflib
import hashlib
import pathlib
import sys

old, new = (pathlib.Path(p).read_text().splitlines() for p in sys.argv[1:3])
out = []
for tag, i, j, k, m in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
    if tag in ("replace", "delete"):
        out.append(f"d{i + 1} {j - i}")
    if tag in ("replace", "insert"):
        out.append(f"a{j} {m - k}")
        out += new[k:m]
here = pathlib.Path(__file__).parent
(here / (sys.argv[3] if len(sys.argv) > 3 else "changes.rcs")).write_text("\n".join(out) + "\n")
print("result sha256:", hashlib.sha256(("\n".join(new) + "\n").encode()).hexdigest())
print("copy that value into RESULTS in build.py")
