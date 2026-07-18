#!/usr/bin/python3

from collections.abc import Callable


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} dealing {power} DMG"


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined(target: str, power: int) -> tuple:
        return (spell1(target, power), spell2(target, power))
    return combined


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplifier(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)
    return amplifier


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def conditional(target: str, power: int) -> str:
        if condition(target, power) is True:
            return spell(target, power)
        return "Spell fizzled"
    return conditional


def spell_sequence(spells: list[Callable]) -> Callable:
    def sequence(target: str, power: int) -> list:
        return [spell(target, power) for spell in spells]
    return sequence


def is_strong(target: str, power: int) -> bool:
    return power > 10


def main() -> None:
    print("=== Higher Realm ===")

    test_values = [11, 20, 6]
    test_targets = ['Dragon', 'Goblin', 'Wizard', 'Knight']

    print("\n1. Testing spell_combiner (Heal + Fireball):")
    combo_spell = spell_combiner(heal, fireball)
    print(combo_spell(test_targets[0], test_values[0]))

    print("\n2. Testing power_amplifier (Fireball x3):")
    mega_fireball = power_amplifier(fireball, 3)
    print(mega_fireball(test_targets[1], test_values[1]))

    print("\n3. Testing conditional_caster"
          " (Condition: Power must be greater than 10):")
    conditional_heal = conditional_caster(is_strong, heal)

    print(f"Strong attempt: "
          f"{conditional_heal(test_targets[2], test_values[1])}")

    print(f"Weak attempt: "
          f"{conditional_heal(test_targets[2], test_values[2])}")

    print("\n4. Testing spell_sequence (Sequence of 3 spells):")

    sequence_spell = spell_sequence([heal, fireball, mega_fireball])
    results = sequence_spell(test_targets[3], test_values[0])

    for result in results:
        print(f"  - {result}")


if __name__ == "__main__":
    main()

if __name__ == "__main__":
    main()
