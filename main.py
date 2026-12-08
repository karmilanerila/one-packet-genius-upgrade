"""One Packet, One Genius Upgrade.

Writes one vivid sentence (<=180 chars) naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl.

The upgrade: bloom the flavour sachet in smoking sesame oil before
the broth goes in. Blooming is the chef's trick -- hot oil wakes the
dried spices in the sachet the way plain boiling water never does,
so the flat packet broth turns smoky and glossy instead of salty
and thin. A home cook can do it tonight with the packet itself plus
one pantry bottle.
"""

import os

ENTRY = " ".join(
    [
        # Technique: bloom the sachet itself, not an extra garnish.
        "Bloom the sachet in a tablespoon of smoking sesame oil for "
        "thirty seconds,",
        # Sensory payoff: aroma + gloss + the second-packet beat.
        "and the flat packet broth turns smoky, glossy, "
        "and suddenly worth a second packet.",
    ]
)

MAX_CHARS = 180


def validate(text):
    """Zero-defect pre-check: one sentence, 1-180 chars, no filler."""
    if not text or len(text) > MAX_CHARS:
        raise SystemExit("entry must be 1-180 characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    return text


def main():
    text = validate(ENTRY.strip())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
