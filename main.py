# Restart Required to Update: The Honest One-Line Popup.
#
# A tiny program for make.fun's bounty of that name. It writes exactly
# one plain-text line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR):
# the brutally honest version of the restart popup, admitting it had
# all lunch to ask and chose the worst possible moment instead.
#
# The line is a fixed string on purpose: the competition runs the
# program twice and expects the same entry both times, so there is no
# randomness, no clock and no model call at runtime. Python 3 standard
# library only.

import os

LINE = (
    "Honest version: restart required to install updates. I had all "
    "lunch to ask, but chose your deadline, 40 unsaved tabs, and a "
    "half-typed email. 'Remind me later' buys you exactly 10 minutes."
)


def main() -> None:
    # Check the line against the competition gate before writing it:
    # one single plain-text line of 1 to 199 characters, with no line
    # breaks of either kind and no leading/trailing whitespace the gate
    # could count against the limit. Failing loudly here beats handing
    # in an entry the gate would refuse.
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("popup line breaks the gate: not a single line")
    if LINE != LINE.strip():
        raise SystemExit("popup line breaks the gate: leading/trailing space")
    if not 1 <= len(LINE) <= 199:
        raise SystemExit(f"popup line breaks the gate: {len(LINE)} chars")
    # The gate reads the file as UTF-8 text; prove the exact bytes we
    # are about to write encode and decode cleanly before touching disk.
    encoded = LINE.encode("utf-8")
    if encoded.decode("utf-8") != LINE:
        raise SystemExit("popup line breaks the gate: not clean UTF-8")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(encoded)
    # Read back what we wrote: the entry on disk must be byte-identical
    # to the line we checked, so a partial write can never slip through.
    with open(path, "rb") as handle:
        if handle.read() != encoded:
            raise SystemExit("popup line failed write-back check")


if __name__ == "__main__":
    main()
