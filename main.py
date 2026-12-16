# The One-Biscuit Ransom
#
# Entrypoint for the make.fun late-excuse bounty: one short excuse for
# being late, in at most 140 characters, that a real person could
# actually send. A neighbour's toddler hides the keys and then charges
# one biscuit for their location -- one small, believable mishap with
# a single twist at the end, no alarm clocks, no traffic, no cat.
# This script checks the line against the gate's rules and writes it
# to /output/entry.txt. Standard library only, no network, so it runs
# identically in the grader (python3 -P -s main.py).

import os

ENTRY = (
    "Sorry I'm late: my neighbour's toddler hid my keys "
    "and charged me one biscuit for their location."
)
LIMIT = 140  # characters, the gate's cap


def check(text):
    """Fail loudly rather than let an invalid line reach the gate."""
    if not text.strip():
        raise SystemExit("entry.txt: empty excuse")
    if "\n" in text:
        raise SystemExit("entry.txt: excuse must be one line")
    if len(text) > LIMIT:
        raise SystemExit(
            "entry.txt: %d characters exceeds %d" % (len(text), LIMIT)
        )
    text.encode("utf-8")  # the gate wants UTF-8 text
    return text


def publish():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8") as handle:
        handle.write(check(ENTRY) + "\n")
    print(ENTRY)


if __name__ == "__main__":
    publish()
