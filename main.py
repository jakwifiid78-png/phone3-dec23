#!/usr/bin/env python3
"""Your Phone at 3%: A One-Line Comedy Contest.

Reasoning: a dying phone's last words should be melodramatic and
petty at once. Professing love to its charger gives it a tragic
romance, and the second half scolds the owner for the most useless
3% behaviour there is -- opening the camera, the hungriest app, just
to check whether it is dying. Instantly clear, one sentence,
104 characters, under the 140 limit.
"""
import os

# Structure: last words, love letter to the charger, scolding for the owner.
LINE = (
    "At 3% my final words are: tell my charger I loved it, and stop "
    "opening the camera to check if I'm dying."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
