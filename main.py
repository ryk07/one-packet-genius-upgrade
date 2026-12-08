#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence (<=180 chars) naming the single best
real-world upgrade for a packet of instant noodles, to /output/entry.txt.
Stdlib only. The output path is fixed by the competition rules.
"""

import os

LINE = (
    "Bloom the spice sachet in smoking-hot oil, melt in a knob of "
    "butter, and finish with lime \u2014 the broth turns smoky, silky, "
    "and bright, like a ramen bar's, not a packet's."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
