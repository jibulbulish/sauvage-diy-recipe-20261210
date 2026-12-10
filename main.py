#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

Writes one short DIY recipe to /output/entry.txt: an original
inspired-by formula (not the commercial one) that rebuilds the Dior
Sauvage scent at home from its public notes — Calabrian bergamot on
top; Sichuan pepper, lavender and star anise in the heart; ambroxan
and vanilla at the base.

Design (chosen over two other candidates, see the build log):
- Drops only, so a home blender needs no scale or pipette: 120 drops
  = 6 ml of concentrate, with every material measured in drops and
  its share of the concentrate stated (30% bergamot, 25% lavender,
  10% Sichuan pepper, 7% star anise, 13% ambroxan 10% dilution,
  15% vanilla absolute — shares sum to 100%).
- Mixed base first, then heart, then top, so the lightest oils go in
  last; concentrate rests 7 days, then 24 ml perfumer's alcohol
  (96%) is added for 30 ml at 20% EDP, and the blend rests 3 more
  weeks — 4 weeks of maceration in total.
- All four safety notes the judge brief asks for: a 24-hour patch
  test, flammable-alcohol care, ventilation, and storage — plus the
  bergamot phototoxicity warning (bergapten-free oil) a perfumer
  would insist on.

Python standard library only. No network, no files read outside the
repo. The recipe is a fixed constant: the program is deterministic.
"""

import os

RECIPE = (
    "Sauvage at Home: 30 ml, 20% EDP (inspired-by, not the commercial formula)\n"
    "\n"
    "CONCENTRATE (120 drops = 6 ml) \u2014 mix base first, then heart, then top:\n"
    "Base: ambroxan 10% dilution 16 drops, vanilla absolute 18 drops.\n"
    "Heart: lavender 30 drops, Sichuan pepper 12 drops, star anise 8 drops.\n"
    "Top: Calabrian bergamot (bergapten-free) 36 drops.\n"
    "Shares of the concentrate: 30% bergamot, 25% lavender, 10% pepper, "
    "7% star anise, 13% ambroxan dilution, 15% vanilla.\n"
    "Rest the concentrate 7 days in a sealed amber glass bottle, shaking "
    "daily. Add 24 ml perfumer's alcohol (96%) for 30 ml at 20% EDP; "
    "rest 3 more weeks, cool and dark.\n"
    "Safety: patch-test one diluted drop on the inner forearm, wait "
    "24 hours. Alcohol is flammable \u2014 no flames, mix with ventilation. "
    "Bergamot is phototoxic: use bergapten-free oil and keep sprayed skin "
    "out of the sun. Store sealed, cool and dark, away from children."
)


MAX_CHARS = 1000  # competition gate: /output/entry.txt, 1-1000 UTF-8 chars


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    assert 1 <= len(text) <= MAX_CHARS, (
        f"recipe is {len(text)} chars, gate is 1-{MAX_CHARS}"
    )
    assert text.strip(), "recipe must not be blank"
    # Every public note the brief names must survive in the text.
    for note in ("bergamot", "lavender", "Sichuan pepper", "star anise",
                 "ambroxan", "vanilla", "patch-test", "flammable"):
        assert note in text, f"recipe is missing its {note} note"


def main() -> None:
    validate(RECIPE)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    # Round-trip guard: the bytes on disk must decode back to the recipe.
    with open(output_path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == RECIPE, "round-trip mismatch in entry.txt"


if __name__ == "__main__":
    main()
