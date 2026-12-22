"""
Golden Hour Bouquet -- a kitchen-table study in radiant florals.

My aim here was never to clone a famous bottle drop for drop.
Instead I treated the published note list like a colour palette:
bright orchard fruit on top, a crowded white-flower heart, and
a soft musky floor underneath so the sparkle has somewhere to land.

Balancing eighteen named notes in ten millilitres is mostly restraint.
Jasmine and lily-of-the-valley carry the heart because they read as
luminous rather than heavy, while tuberose is kept smaller so it
creams the blend instead of turning it soapy or overwhelming.
Pear and melon open the scent with a watery sweetness, and the
citrus pair keeps that sweetness from feeling like syrup.
Magnolia bridges fruit and flower, which is why it sits with the top
even though its petals hint at the bouquet waiting below.
In the base, musk does the quiet work of longevity, vanilla rounds
the edges, cedar adds a dry spine, and blackberry echoes the plum
so the dry-down still feels fruity after the first hour fades.
Gram weights were chosen over drops because kitchen scales repeat
better than droppers, whose size varies from bottle to bottle.
The resting period matters as much as the formula: sharp alcohol
notes soften, and separate flowers start smelling like one bouquet.
"""

import os


# The entry is deliberately compact: a beginner should be able to
# read the whole recipe aloud while standing at a kitchen counter.
# Every named note from the brief appears exactly once, grouped by
# the order in which it should meet the carrier liquid.
ENTRY = (
    "Golden Hour Bouquet (inspired-by, not the original formula) "
    "- 10 ml spray bottle\n"
    "Carrier: 8.0 g perfumer's alcohol (or fractionated coconut "
    "oil for a roll-on).\n"
    "Base: musk accord 0.30 g, vanilla 0.20 g, cedarwood 0.15 g, "
    "blackberry 0.10 g.\n"
    "Heart: jasmine 0.35 g, lily-of-the-valley 0.25 g, tuberose "
    "0.20 g, freesia 0.15 g, rose 0.15 g, orchid 0.10 g, plum "
    "0.10 g, violet 0.08 g.\n"
    "Top: pear 0.20 g, melon 0.15 g, magnolia 0.15 g, peach "
    "0.12 g, mandarin 0.10 g, bergamot 0.10 g.\n"
    "Use cosmetic fragrance oils/accords only. Add base to the "
    "carrier and swirl, stir in the heart, then finish with the "
    "top notes; shake for 30 seconds. Rest sealed in a "
    "dark, cool cupboard for 14 days, shaking daily during the "
    "first week. Safety: patch-test one drop inside the elbow "
    "for 24 hours "
    "before wearing; stop if irritated, avoid broken skin, and "
    "respect each supplier's IFRA limits."
)


def choose_destination():
    """Prefer the contest output folder, fall back to this folder."""
    # The judging harness mounts /output when it runs the program.
    # On a home machine that folder usually does not exist, so a
    # local entry.txt keeps the script useful for a quick preview.
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return os.path.join("/output", "entry.txt")
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    """Write the recipe to disk and echo it for a visual check."""
    destination = choose_destination()
    # Explicit UTF-8 keeps apostrophes and dashes identical on
    # every operating system the judge might use.
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
