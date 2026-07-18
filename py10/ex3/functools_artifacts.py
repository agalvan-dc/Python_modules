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


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    


def memoized_fibonacci(n: int) -> int:



def spell_dispatcher() -> Callable[[Any], str]:


def main() -> None:
    print("=== Memory Depths ===")

    print("Testing spell reducer...")


if __name__ == "__main__":
    main()
