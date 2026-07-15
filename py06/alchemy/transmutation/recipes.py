#!/usr/bin/python3

from .. import potions
from elements import create_fire


def lead_to_gold() -> str:
    air = potions.alchemy.create_air()
    strength = potions.strength_potion()
    fire = create_fire()
    spell = "Recipe transmuting Lead to Gold:"
    return f"{spell} brew '{air}' and '{strength}' mixed with '{fire}'"
