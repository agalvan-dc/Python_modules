#!/usr/bin/python3

import ex0


def verify(factory: ex0.CreatureFactory) -> None:
    base_creature = factory.create_base()
    print(base_creature.describe())
    print(base_creature.attack())

    evolved_creature = factory.create_evolved()
    print(evolved_creature.describe())
    print(evolved_creature.attack())


def battle(flame: ex0.CreatureFactory, water: ex0.CreatureFactory) -> None:
    base_flame = flame.create_base()
    base_water = water.create_base()

    print(base_flame.describe())
    print("vs")
    print(base_water.describe())
    print("fight!")

    print(base_flame.attack())
    print(base_water.attack())


def main() -> None:
    flame_factory = ex0.FlameFactory()
    aqua_factory = ex0.AquaFactory()

    print("Testing fire factory")
    verify(flame_factory)
    print("\n Testing water factory")
    verify(aqua_factory)

    print("\nTesting battle")
    battle(flame_factory, aqua_factory)


if __name__ == "__main__":
    main()
