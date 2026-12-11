#!/usr/bin/env python3
"""Write one entry for "Your Dog's One-Line Yelp Review of Living With You" to /output/entry.txt.

The entry is "Rug With Feelings, Rebooking": plain UTF-8 text under the 199-character
competition cap, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = 'Four stars: he steps over me in the hallway like a rug with feelings, locks the trash like Fort Knox, then wordlessly moves his feet so I get the warm spot — rebooking.'


def main():
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
