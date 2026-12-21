#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one sentence (at most 180 characters) naming a single upgrade
that turns a packet of instant noodles into a restaurant-grade bowl:
a brown-butter miso bloom, where the seasoning is toasted in foaming
brown butter before white miso and lime zest turn the broth into a
glossy, caramel-deep coating for the noodles.
"""

import os

LINE = (
    "Bloom the seasoning in a knob of foaming brown butter with garlic, "
    "whisk in white miso and lime zest, and the broth turns nutty, "
    "caramel-deep and glossy on every springy strand."
)

MAX_CHARS = 180


def main() -> None:
    # Guard the competition caps: one sentence, within the limit.
    assert len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE.endswith(".") and LINE.count(".") == 1
    assert "\n" not in LINE

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
