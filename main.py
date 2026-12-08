#!/usr/bin/env python3
"""make.fun entry: One Packet, One Genius Upgrade.

Writes one vivid sentence naming the single best real-world upgrade that
turns a packet of instant noodles into a restaurant-grade bowl, to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
"""

import os

ENTRY = "Off the heat, whisk a knob of cold butter and a spoon of white miso into the broth until it turns glossy, nutty, and silky — Sapporo miso-butter ramen, from one packet."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
