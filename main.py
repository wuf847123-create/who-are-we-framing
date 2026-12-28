"""Your fridge's funniest one-line complaint, for make.fun.

Final pick after cross-judging: Muse drafted 10 candidates,
then GPT-6.3 Astra (ChatGPT Work mode) produced 25 of its own
and cross-judged Muse's 10 (best Muse line: the kale bought
with confidence, 9.2/10). The combined winner was GPT's empty
milk carton line: three escalating beats -- the empty carton
put back, "You live alone" eliminating every other culprit,
and the fridge asking who they are framing, which makes it an
accomplice rather than an observer. This revision replaces the
first draft's inspiration/disappointment line with that winner
and adds rule guards plus a byte-for-byte readback check.
77 characters, under the 280-character cap.
"""

import os
from pathlib import Path

LINE = (
    "You put the empty milk carton back in me. You live alone. "
    "Who are we framing?"
)

MAX_CHARS = 280
OUTPUT_NAME = "entry.txt"
EXPECTED_CHARS = 77


def check_line(line: str) -> None:
    """Guard the bounty rules: one plain line, 1-280 characters."""
    assert "\n" not in line, "entry must be a single line"
    assert line == line.strip(), "entry must not have outer whitespace"
    assert len(line) == EXPECTED_CHARS, (
        f"expected {EXPECTED_CHARS} characters, got {len(line)}"
    )
    assert 1 <= len(line) <= MAX_CHARS, f"entry exceeds {MAX_CHARS} characters"
    # All three beats of the joke must survive edits.
    for part in ("empty milk carton", "You live alone", "Who are we framing?"):
        assert part in line, f"missing required part: {part}"
    # Plain ASCII only: no smart quotes or hidden unicode that could
    # render differently for the judges than it reads here.
    assert line.isascii(), "entry must be plain ASCII"
    assert line.count(".") == 2, "entry keeps its three-beat rhythm"


def main() -> None:
    check_line(LINE)
    print(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / OUTPUT_NAME
    target.write_text(LINE + "\n", encoding="utf-8")
    # Read the file back and verify it matches byte for byte.
    written = target.read_text(encoding="utf-8")
    assert written == LINE + "\n", "written entry does not match LINE"
    raw = target.read_bytes()
    assert raw == (LINE + "\n").encode("utf-8"), "entry.txt bytes differ"
    print(f"Wrote {target} ({len(raw)} bytes, verified identical)")


if __name__ == "__main__":
    main()
