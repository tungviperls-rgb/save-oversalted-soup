"""A fifteen-minute rescue for a pot that took one salt shake too many.

The trick is subtraction before seasoning: half the salty liquid leaves
the pot for the fridge, plain boiling water and frozen vegetables take
its place, and only then do lemon and oil tidy up the flavour. Nothing
here hides the salt under sugar or starch; the salt itself is diluted.
"""

import os
from pathlib import Path

# Each tuple item is one printed line of the rescue plan, in serving order.
RESCUE_LINES = (
    "1. Minute 0: kettle on. Ladle half the soup (1.5 litres from a 3-litre pot) into a shallow container; label 'salty: dilute 1:1', fridge when steaming stops.",
    "2. Minutes 3-5: refill to the original level with boiling water; stir.",
    "3. Minutes 5-12: add 300g frozen peas, sweetcorn and diced carrots; simmer 7 minutes. No chopping.",
    "4. Minutes 12-15: taste; add 2 teaspoons lemon juice, 1 tablespoon oil. Still too salty? Swap 500ml soup for 500ml boiling water, simmer 2 minutes.",
    "5. Serve with plain bread, ready near minute 15, five minutes spare.",
    "Why it works: dilution removes salt rather than masking it; half out and unsalted volume in roughly halves salt per spoonful.",
)


def render_rescue_text() -> str:
    """Stitch the plan lines back into the exact block that gets served."""
    return "\n".join(RESCUE_LINES)


def pick_writable_folder(beside_script: Path) -> Path:
    """Prefer the configured output folder, then /output, then this folder.

    A tiny probe file proves a candidate can really be written to before
    we trust it with the entry, so a read-only mount never eats the result.
    """
    candidates: list[Path] = []
    configured = os.getenv("MAKEFUN_OUTPUT_DIR")
    if configured:
        candidates.append(Path(configured).expanduser())
    candidates.append(Path("/output"))
    candidates.append(beside_script)

    for folder in candidates:
        try:
            folder.mkdir(parents=True, exist_ok=True)
            # PID in the name keeps two simultaneous runs from probing
            # over each other's file in a shared output folder.
            probe = folder / f".soup-write-probe-{os.getpid()}"
            probe.write_text("writable\n", encoding="utf-8")
            probe.unlink(missing_ok=True)
        except OSError:
            continue
        return folder
    return beside_script


def serve() -> None:
    """Write the plan to entry.txt and echo it for whoever is cooking."""
    soup_text = render_rescue_text()
    script_folder = Path(__file__).resolve().parent
    destination = pick_writable_folder(script_folder)
    (destination / "entry.txt").write_text(soup_text + "\n", encoding="utf-8")
    print(soup_text)


if __name__ == "__main__":
    serve()
