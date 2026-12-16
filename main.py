#!/usr/bin/env python3
"""Write the rescue plan for an oversalted vegetable soup."""

import os
import stat
from pathlib import Path

ENTRY = """1. (0-2 min) Ladle half the soup into a bowl; leave to cool, then chill later as labelled stock.
2. (2-4 min) Refill the pot with the same volume of unsalted water or stock (1.5 litres for a 3-litre pot).
3. (4-14 min) Add 1 cup frozen peas or corn and 1 small potato in tiny dice; simmer 10 minutes until tender.
4. (14-17 min) Taste. Stir in 1 teaspoon lemon juice or vinegar and 1 tablespoon oil; simmer 2 minutes. Still too salty? Add 250 ml water.
5. (17-20 min) Serve over unsalted rice or with plain bread.
Why it works: replacing half with unsalted liquid halves salt per spoonful; saved half seasons tomorrow's pot."""


def output_path() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    try:
        fallback = Path("/output")
        fallback.mkdir(parents=True, exist_ok=True)
        if os.access(fallback, os.W_OK):
            return fallback / "entry.txt"
    except OSError:
        pass
    return Path("./output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)


if __name__ == "__main__":
    main()
