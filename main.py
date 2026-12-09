"""How to make a Madam Moiselle-inspired perfume in 280 characters.

Dense DIY recipe: every note family with drop counts, maceration
time, dilution, and a safety note. Writes the entry to entry.txt
in the make.fun output directory and enforces the tight cap.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "30ml DIY: 25.5ml perfumer's alcohol + drops—"
    "orange12 mandarin10 bergamot14 orangeblossom8 / Turkish-rose16 "
    "jasmine12 ylang6 mimosa6 / patchouli14 white-musk10 vanilla8 "
    "vetiver5 tonka6 opoponax5. Rest dark 21d, shake daily, chill+"
    "filter. ≈15% oils; patch-test, avoid sun on skin."
)
MAX_CHARS = 280


def main() -> int:
    if len(ENTRY) > MAX_CHARS:
        print(f"entry is {len(ENTRY)} chars, cap is {MAX_CHARS}", file=sys.stderr)
        return 1
    for marker in ("patchouli14", "21d", "patch-test"):
        if marker not in ENTRY:
            print(f"recipe is missing {marker!r}", file=sys.stderr)
            return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        out_file.chmod(0o644)
    except PermissionError:
        pass
    print(f"wrote {len(ENTRY)} chars to {out_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
