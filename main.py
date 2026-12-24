"""One word for this Wi-Fi speed, plus the evidence.

The router is not slow in any measurable way. It is worse than slow:
it has seen the request, it is apparently composing a reply, and it
has been composing that reply since Tuesday.
"""

import os

WORD = "Ghosted"
NOTE = "Router's been \"typing...\" since Tuesday."


def entry_text() -> str:
    return f"{WORD}. {NOTE}"


def check_limits(text: str) -> None:
    """Fail loudly rather than hand the judge an invalid entry.

    The contest allows one word for the speed, then a note of at most
    eight words and 100 characters, all inside 180 characters.
    """
    if len(WORD.split()) != 1:
        raise ValueError("the speed must be exactly one word")
    if len(NOTE.split()) > 8:
        raise ValueError("the note runs past eight words")
    if len(NOTE) > 100:
        raise ValueError("the note runs past 100 characters")
    if not 1 <= len(text) <= 180:
        raise ValueError("the entry runs past 180 characters")


def main() -> None:
    text = entry_text()
    check_limits(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
