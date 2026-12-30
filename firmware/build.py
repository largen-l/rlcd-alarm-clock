#!/usr/bin/env python3
"""Build the full ESPHome configurations for the clock: rlcd-alarm-clock.yaml, and
rlcd-alarm-clock-simple.yaml without echo cancelling.

The clock started from an ESPHome configuration by Jorgen Steen that has no licence, so this
repository does not contain a copy of it. This script downloads that file from his repository,
at a fixed version, and applies this project's own changes to it.

usage: python3 build.py                  download, build
       python3 build.py --upstream FILE  use a copy you already have
Needs only Python 3.8 or later.
"""
import argparse
import hashlib
import pathlib
import urllib.request

COMMIT = "0dcfb946e6a5ba0a4d01b1b6bbcf77e6d2efd863"
URL = f"https://raw.githubusercontent.com/JorgenSteen/waveshare_esp_rlcd/{COMMIT}/esp-ws-disp-voice.yaml"
UPSTREAM_SHA256 = "f58eca89861b76ac1cac27565a2a7193cf65bb4fa1c61f8747a26b85906d63b0"
RESULTS = {
    # result file: (changes, SHA-256 of the result)
    "rlcd-alarm-clock.yaml": ("changes.rcs", "7ba9d0c182a5f5a763e4b3da6d6cfb17bf4e2bbfe3dcf6310eaec72de570b5df"),
    "rlcd-alarm-clock-simple.yaml": ("changes-simple.rcs", "79c3bc887c9c4a9c64a1984a19e0d23700b7e90fc39316e6d02a6f6ee762e6de"),
}


def check(data, expected, what):
    if hashlib.sha256(data).hexdigest() != expected:
        raise SystemExit(f"{what} is not the version this script expects, so it was not written.")


def apply_changes(old, changes):
    """Apply a `diff -n` style list of changes. Line numbers refer to the old file."""
    new, at, i = [], 0, 0
    while i < len(changes):
        kind, (line, count) = changes[i][0], map(int, changes[i][1:].split())
        i += 1
        if kind == "d":
            new += old[at : line - 1]
            at = line - 1 + count
        elif kind == "a":
            new += old[at:line]
            at = max(at, line)
            new += changes[i : i + count]
            i += count
        else:
            raise SystemExit("changes.rcs is damaged")
    return new + old[at:]


def main():
    args = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    args.add_argument("--upstream", type=pathlib.Path)
    given = args.parse_args().upstream
    here = pathlib.Path(__file__).parent
    data = given.read_bytes() if given else urllib.request.urlopen(URL, timeout=30).read()
    check(data, UPSTREAM_SHA256, "The upstream file")
    upstream = data.decode().splitlines()
    for name, (changes, expected) in RESULTS.items():
        lines = apply_changes(upstream, (here / changes).read_text().splitlines())
        result = ("\n".join(lines) + "\n").encode()
        check(result, expected, name)
        (here / name).write_bytes(result)
        print(f"Wrote {here / name}")


if __name__ == "__main__":
    main()
