"""Title: Free Returns

Drafts considered (GPT multi-draft, critique, judge rounds directed by me):
1. The twins next door charge a cookie per hoof. I had to bake.
   - inventive, but too many invented rules for one joke.
2. I followed a red light through the fog for miles. Then Rudolph
   took Exit 12. - clean, but the mistaken-taillight premise is familiar.
3. Getting your bike down the wrong chimney was the easy part.
   - winner: one word, "wrong", and the reader pictures Santa
   wrestling a bicycle back up a chimney. The excuse is the evidence.

Revision note: first draft said "back up your neighbor's chimney";
cutting it to "the easy part" lets the reader finish the scene.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late. Getting your bike down the wrong chimney "
    "was the easy part."
)
LIMIT = 140


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, limit {LIMIT}, the bike is the evidence)")


if __name__ == "__main__":
    main()
