"""The Robots Moved In: One-Line Joke Contest.

Writes a single-line joke about robots quietly taking over everyday
life to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).
"""

import os

# One sharp line: the kettle that gives advice. The twist is that the
# appliance handing out life wisdom is itself a drama queen that only
# knows how to scream when it boils and clam up when you need it most.
JOKE = (
    "My smart kettle gives me life advice now, which is rich from an "
    "appliance whose entire personality is screaming when it boils and "
    "clamming up the moment I actually need it."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

    # Best-effort local copy for manual inspection; the grading sandbox
    # is read-only, so a failure here must never break the run.
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(JOKE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
