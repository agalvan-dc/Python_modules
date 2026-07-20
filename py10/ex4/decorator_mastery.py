#!/usr/bin/env python3

import functools
import time
from typing import staticmethod, Any
from collections.abc import Callable
import inspect


def spell_timer(func) -> Callable:
    @functools.wraps(func)
    def wrapper() -> Any:
        print(f"Casting {func.__name__}...")

        start_time = time.perf_counter()
        result = func()

        end_time = time.perf_counter()
        execution_time = end_time - start_time

        print(f"Spell completed in {execution_time:.3f} seconds")

        return result

    return wrapper


def power_validator(min_power: int) -> Callable:
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            sig = inspect.signature(func)
            bound_args = sig.bind(*args, **kwargs)
            bound_args.apply_defaults()

            power = bound_args.arguments.get('power')

            if power is not None and power >= min_power:
                return func(*args, **kwargs)
            else:
                return "Insufficient power for this spell"
        return wrapper
    return decorator


def retry_spell(max_attempts: int) -> Callable:
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt < max_attempts:
                        print("Spell failed, retrying... "
                              f"(attempt {attempt}/{max_attempts})")
                    else:
                        return "Spell casting failed after "
                    f"{max_attempts} attempts"
        return wrapper
    return decorator


@spell_timer
def fireball() -> str:
    time.sleep(0.101)
    return "Fireball cast!"


@retry_spell(max_attempts=3)
def failing_spell() -> str:
    raise ValueError("Fizzle")


@retry_spell(max_attempts=3)
def waaaagh_spell() -> str:
    return "Waaaaaaagh spelled !"


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) < 3:
            return False
        return all(c.isalpha() or c.isspace() for c in name)

    @power_validator(min_power=10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


def main() -> None:

    print("Testing spell timer...")
    result = fireball()
    print(f"Result: {result}")

    print("Testing retrying spell...")
    print(failing_spell())
    print(waaaagh_spell())

    print("Testing MageGuild...")
    print(MageGuild.validate_mage_name("Gandalf the Grey"))
    print(MageGuild.validate_mage_name("M4g3_99"))

    guild = MageGuild()
    print(guild.cast_spell("Lightning", power=15))
    print(guild.cast_spell("Fireball", power=5))


if __name__ == "__main__":
    main()
