#!/usr/bin/env python3
"""Write a short rescue plan for an oversalted pot of vegetable soup."""

import os
import sys

ENTRY = """1. Ladle half the soup into a bowl; cover and chill it as tomorrow's salty stock base.
2. Top the pot back up with the same volume of plain water (about 1.5 litres for a 3-litre pot).
3. Add 2 diced carrots, 1 diced potato and 1 chopped onion, all unsalted; simmer 10 minutes.
4. Taste. Stir in 1 teaspoon lemon juice or vinegar and 1 tablespoon olive oil; simmer 2 more minutes. Still sharp? Add 250 ml water.
5. Serve with plain bread or unsalted rice.
Why it works: halving the soup and replacing it with water halves the salt in every spoonful, while the saved half seasons tomorrow's pot.
"""


def write_entry():
    targets = ["/output/entry.txt", os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")]
    for target in targets:
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(ENTRY)
            os.chmod(target, 0o644)
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main():
    write_entry()
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
