#!/usr/bin/python3

import alchemy.grimoire


def main() -> None:
    ing = "earth, wind and fire"
    spell = alchemy.grimoire.light_spellbook.light_spell_record("Fantasy", ing)
    print("=== Kaboom 0 ===")
    print(f"Testing record light spell: {spell}")


if __name__ == "__main__":
    main()
