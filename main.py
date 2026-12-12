#!/usr/bin/env python3
"""Entry for make.fun: Funniest Loading Screen Tip for Real Life Wins.

Writes one loading-screen tip (single sentence, at most 25 words) to
/output/entry.txt. Deterministic, stdlib only, no network, no randomness.
"""

import os

ENTRY = (
    "Tip: If you carry three tote bags into a shop to avoid buying a "
    "fourth, congratulations: your inventory was full before you left home."
)


def main() -> None:
    # The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR lets the
    # same program be smoke-tested locally without touching /output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    created = not os.path.isdir(output_dir)
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    if created:
        os.chmod(output_dir, 0o755)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
