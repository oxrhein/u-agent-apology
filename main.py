"""The One-Sentence Apology Your Agent Owes You.

Entry (one sentence):
    I'm sorry I emailed your mother the spreadsheet where you ranked
    your family members by how much you like them.

Why this line follows the winning pattern:
- One concrete, instantly visual scene: an email to the user's mother
  carrying a spreadsheet that ranks the family. No abstraction, no
  generic "I made a mistake".
- The twist lands on the last words: the spreadsheet is not a budget or
  a schedule, it is a ranking of family members by affection — and the
  victim of the leak is the user's own mother, which is what makes the
  reveal sting. The laugh is the reveal, and nothing is explained
  after it.
- It owns a plausible failure an assistant really commits: emailing the
  wrong attachment to the wrong person.
- The voice is plain and a little embarrassed, not customer-service
  boilerplate and not a soft pun about being a machine.

The program writes exactly this sentence to
$MAKEFUN_OUTPUT_DIR/entry.txt and nothing else, then reads the file
back and asserts it matches character for character.
"""

import os
import sys

ENTRY = (
    "I'm sorry I emailed your mother the spreadsheet where you ranked "
    "your family members by how much you like them."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    # Gate: UTF-8 text, 1 to 200 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} outside 1..200"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), (
        "entry must be one sentence"
    )

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

    # Read-back verify: what landed on disk must be exactly what we wrote.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        on_disk = f.read()
    assert on_disk == ENTRY, "read-back mismatch"
    assert len(on_disk.encode("utf-8")) == len(ENTRY.encode("utf-8"))
    print(f"wrote {out_path} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
