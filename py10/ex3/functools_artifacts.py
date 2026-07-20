#!/usr/bin/python3

import functools
import operator
from collections.abc import Callable
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:
    if operation == "add":
        return functools.reduce(operator.add, spells)
    elif operation == "multiply":
        return functools.reduce(operator.mul, spells)
    elif operation == "max":
        return functools.reduce(max, spells)
    elif operation == "min":
        return functools.reduce(min, spells)
    return 0


def based_enchantment(power: int, element: str, target: str) -> str:
    return f"[{element} lvl {power}] {target}"


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    return {
        'earthen': functools.partial(base_enchantment, 50, 'Earthen'),
        'frozen': functools.partial(base_enchantment, 50, 'Frozen'),
        'flaming': functools.partial(base_enchantment, 50, 'Flaming')
    }


@functools.lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n < 2:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


@functools.singledispatch
def spell_dispatcher(spell_data: Any) -> Callable[[], str]:
    def default_spell() -> str:
        return "Unknown spell type"
    return default_spell


@spell_dispatcher.register
def _(spell_data: str) -> Callable[[], str]:
    def cast_verbal() -> str:
        return f"Enchantment: {spell_data}"
    return cast_verbal


@spell_dispatcher.register
def _(spell_data: int) -> Callable[[], str]:
    def cast_kinetic() -> str:
        return f"Damage spell: {spell_data} damage"
    return cast_kinetic


@spell_dispatcher.register
def _(spell_data: list) -> Callable[[], str]:
    def cast_multi() -> str:
        return f"Multi-cast: {len(spell_data)} spells"
    return cast_multi


def main() -> None:
    print("Testing spell reducer...")

    spells = [10, 20, 30, 40]
    print(f"Sum: {spell_reducer(spells, 'add')}")
    print(f"Product: {spell_reducer(spells, 'multiply')}")
    print(f"Max: {spell_reducer(spells, 'max')}")

    print("Testing memoized fibonacci...")
    print(f"Fib(0): {memoized_fibonacci(0)}")
    print(f"Fib(1): {memoized_fibonacci(1)}")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")

    print("Testing spell dispatcher...")

    print(spell_dispatcher("fireball")())
    print(spell_dispatcher(["Fire", "Ice", "Lightning"])())
    print(spell_dispatcher({"magia": "oscura"})())


if __name__ == "__main__":
    main()
