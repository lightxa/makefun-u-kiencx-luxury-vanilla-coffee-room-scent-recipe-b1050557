"""Write a luxury vanilla-coffee room scent recipe to /output/entry.txt."""

import os

TITLE = "Velvet Espresso Vanilla Simmer"

INGREDIENTS = (
    "You need: 750 ml water; 3 tbsp dark coffee grounds; 1 vanilla pod, "
    "split and scraped; 2 tsp dark brown sugar; 1 tsp cocoa nibs; 1 strip "
    "orange peel, pith removed; 1/2 cinnamon stick; pinch of sea salt; "
    "1 tsp vanilla extract."
)

STEPS = (
    "1. Add all but extract to a pan. 2. Heat to first bubbles; "
    "simmer gently, lid ajar, 20 minutes, stirring twice. 3. Top up with "
    "hot water if below 500 ml. 4. Off heat, stir in extract; rest 5 "
    "minutes. Rewarm gently up to 2 hours, keeping water in pan."
)

SCENT = (
    "Dark espresso melts into creamy vanilla; brown sugar and cocoa add "
    "praline warmth, while orange and cinnamon lift the finish, like a "
    "luxury cafe after rain."
)

SAFETY = (
    "Room scent only; do not drink or apply to skin. Never leave simmering "
    "unattended; keep from children and pets; discard when cool."
)


def build_entry() -> str:
    return "\n\n".join([TITLE, INGREDIENTS, STEPS, SCENT, SAFETY]) + "\n"


def main() -> None:
    entry = build_entry()
    assert 1 <= len(entry) <= 800, len(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
