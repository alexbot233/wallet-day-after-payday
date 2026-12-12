"""Design notes: the wallet speaks in first person, so the line owns its
mistakes instead of reporting them. Exact figures ($2,400, $47.90, $23) keep
it concrete, while the eleven-minutes arc compresses the whole rich-at-
midnight, drained-by-noon payday story into one breath. The closing
"receipt with a zipper" metaphor gives it attitude and a memorable image.
The line is 174 characters, inside the 200-character gate, with no trailing
newline.
"""

import os
from pathlib import Path

ENTRY_LINE = (
    "At midnight I held $2,400. Eleven minutes later, rent took half, the "
    "Steam sale took $47.90, then your 'small' $23 bubble tea. I'm not a "
    "wallet — I'm a receipt with a zipper."
)


def main() -> None:
    out_dir = os.environ.get("OUT_DIR")
    target = Path(out_dir) / "entry.txt" if out_dir else Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
