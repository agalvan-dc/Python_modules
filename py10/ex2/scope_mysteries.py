#!/usr/bin/python3

from collections.abc import Callable
from typing import Any


def mage_counter() -> Callable:
    count = 0

    def counter() -> int:
        nonlocal count
        count += 1
        return count

    return counter


def spell_accumulator(initial_power: int) -> Callable:
    def accum(addition: int) -> int:
        nonlocal initial_power
        initial_power += addition
        return initial_power
    return accum


def enchantment_factory(enchantment_type: str) -> Callable:
    def enchant(item: str) -> str:
        return f"{enchantment_type} {item}"
    return enchant


def memory_vault() -> dict[str, Callable]:
    memory: dict[str, Callable] = {}

    def store(key: Any, value: Any) -> None:
        memory[key] = value

    def recall(key: Any) -> str:
        return memory.get(key, "Memory not found")

    return {'store': store, 'recall': recall}


def main() -> None:
    print("=== Memory Depths ===")

    initial_powers = [66, 38, 63]
    power_additions = [6, 17, 12, 16, 11]
    enchantment_types = ['Earthen', 'Frozen', 'Flaming']
    items_to_enchant = ['Ring', 'Wand', 'Cloak', 'Amulet']

    print("\nTesting mage counter...")
    counter_a = mage_counter()
    counter_b = mage_counter()
    print(f"counter_a call 1: {counter_a()}")
    print(f"counter_a call 2: {counter_a()}")
    print(f"counter_b call 1: {counter_b()}")

    print("\nTesting spell accumulator...")
    base_power = initial_powers[0]
    accumulator = spell_accumulator(base_power)

    add_1 = power_additions[0]
    print(f"Base {base_power}, add {add_1}: {accumulator(add_1)}")

    add_2 = power_additions[1]
    print(f"Base {base_power}, add {add_2}: {accumulator(add_2)}")

    print("\nTesting enchantment factory...")
    flaming_enchant = enchantment_factory(enchantment_types[2])
    frozen_enchant = enchantment_factory(enchantment_types[1])

    print(flaming_enchant(items_to_enchant[0]))
    print(frozen_enchant(items_to_enchant[1]))

    print("\nTesting memory vault...")
    vault = memory_vault()
    store = vault['store']
    recall = vault['recall']

    print("Store 'secret' = 42")
    store('secret', 42)
    print(f"Recall 'secret': {recall('secret')}")
    print(f"Recall 'unknown': {recall('unknown')}")


if __name__ == "__main__":
    main()
