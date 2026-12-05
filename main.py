"""Dead Letter Office: the four-line game pitch for The Hundred-Play Pitch Jam.

The program writes one four-line pitch for an original game into
/output/entry.txt: a Name line, a one-sentence Hook, the Core loop of the
first 30 seconds, and a Why replay line. Standard library only, no
network access, no secrets, and the same bytes come out on every run:
the entry is rendered twice in-process and the run aborts unless both
renders are identical, then the written file is read back and compared
byte for byte.
"""

import os

# Four lines, each labelled so the judge can see every part the brief
# asks for: Name, Hook, Core loop, Why replay.
PITCH_LINES = (
    "Name: Dead Letter Office",
    "Hook: You sort undeliverable mail for the dead, and every letter "
    "you misdeliver rewrites someone's afterlife.",
    "Core loop: In your first 30 seconds you slit one envelope, read "
    "its three clues, and stamp it to one of six afterlives before your "
    "candle burns down.",
    "Why replay: Each run deals a new stack of 40 letters from 200 "
    "handwritten ones, and every letter you misdeliver sends its ghost "
    "to haunt your office on the next run.",
)

MAX_CHARS = 800
MAX_WORDS = 120
GENERIC_LABELS = ("roguelike", "sandbox", "battle royale")


def reject(message):
    """Abort the run with a plain-language reason."""
    raise SystemExit(message)


def validate_pitch(lines):
    """Run the bounty gate over the pitch; return the cleaned text.

    The gate: exactly four lines (Name, Hook, Core loop, Why replay),
    1 to 800 characters, at most 120 words, not blank, the Hook exactly
    one sentence long, and no generic genre label standing in for a
    concrete twist.
    """
    if len(lines) != 4:
        reject(f"pitch must be exactly four lines, got {len(lines)}")
    labels = ("Name:", "Hook:", "Core loop:", "Why replay:")
    for line, label in zip(lines, labels):
        if not line.startswith(label):
            reject(f"line must start with {label!r}: {line!r}")
    text = "\n".join(line.strip() for line in lines)
    if not text.strip():
        reject("pitch is empty or only whitespace")
    if len(text) > MAX_CHARS:
        reject(f"pitch is {len(text)} characters, over the {MAX_CHARS} limit")
    words = text.split()
    if len(words) > MAX_WORDS:
        reject(f"pitch is {len(words)} words, over the {MAX_WORDS} limit")
    hook = lines[1][len("Hook:"):].strip()
    if hook.count(". ") or hook.count("! ") or hook.count("? "):
        reject("hook must be exactly one sentence")
    lowered = text.lower()
    for label in GENERIC_LABELS:
        if label in lowered:
            reject(f"pitch leans on the generic label {label!r}")
    return text


def render_entry():
    """Return the exact bytes the entry file must hold."""
    return (validate_pitch(PITCH_LINES) + "\n").encode("utf-8")


def main():
    first = render_entry()
    second = render_entry()
    if first != second:
        reject("nondeterministic render: two passes disagree")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(first)
    with open(target, "rb") as handle:
        written = handle.read()
    if written != first:
        reject("written entry.txt does not match the rendered bytes")
    text = first.decode("utf-8").strip()
    print(f"wrote {target}: {len(text)} characters, "
          f"{len(text.split())} words, {len(first)} bytes")


if __name__ == "__main__":
    main()
