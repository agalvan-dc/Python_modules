#!/usr/bin/python3

import alchemy.potions
from elements import create_fire


def lead_to_gold() -> None:
    air = alchemy.create_air()
    strength = alchemy.potions.strength_potion()
    fire = create_fire()
    spell = "Recipe transmuting Lead to Gold:"
    return f"{spell} brew '{air}' and '{strength}' mixed with '{fire}'"
