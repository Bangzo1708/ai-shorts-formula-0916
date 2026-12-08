"""Best AI Shorts formula entry: writes one <=280-char formula to /output/entry.txt."""

import os

ENTRY = (
    "H0-2:06:00 alarm,bal.up 'AI farmed while I slept-except03:30' "
    "loop:what broke?C:word-sync MontserratXB64 low3rd,yellow$/times."
    "B:2-12 02:00 claim;12-25 03:30 wrong(rehook);25-40 05:00 retry;"
    "40-52 bal.now;52-58 tomorrow?->alarm."
    "T:Runway9:16,ElevenLabs1.05x,CapCut,1080x1920/30fps"
)

assert 1 <= len(ENTRY) <= 280


def main() -> None:
    path = "/output/entry.txt"
    try:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except FileNotFoundError:
        os.makedirs("/output", exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
