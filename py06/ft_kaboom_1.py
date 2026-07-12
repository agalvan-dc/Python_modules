#!/usr/bin/python3


def main() -> None:
    print("=== Kaboom 1 ===")
    print("Access to alchemy/grimoire/dark_spellbook.py directly")
    try:
        import alchemy.grimoire.dark_spellbook
        ing = "frogs"
        name = "Torsion"
        spell = alchemy.grimoire.dark_spellbook.dark_spell_record(name, ing)
        print(f"Test import now - {spell}")
    except Exception as e:
        print(f"Test import now - {e}")


if __name__ == "__main__":
    main()
