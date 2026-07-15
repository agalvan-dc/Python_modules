#!/usr/bin/python3

import ex1


def HealFactory(factory: ex1.HealingCreatureFactory) -> None:
    base_creature = factory.create_base()
    evolved_creature = factory.create_evolved()

    print("\nbase:")
    print(base_creature.describe())
    print(base_creature.attack())
    print(base_creature.heal())

    print("\nevolved:")
    print(evolved_creature.describe())
    print(evolved_creature.attack())
    print(evolved_creature.heal())


def TransformFactory(factory: ex1.TransformingCreatureFactory) -> None:
    base_creature = factory.create_base()
    evolved_creature = factory.create_evolved()

    print("\nbase:")
    print(base_creature.describe())
    print(base_creature.attack())
    print(base_creature.transform())
    print(base_creature.attack())
    print(base_creature.revert())

    print("\nevolved:")
    print(evolved_creature.describe())
    print(evolved_creature.attack())
    print(evolved_creature.transform())
    print(evolved_creature.attack())
    print(evolved_creature.revert())


def main() -> None:
    heal = ex1.HealingCreatureFactory()
    transform = ex1.TransformingCreatureFactory()

    print("Testing Creature with healing capability")
    HealFactory(heal)

    print("Testing Creature with transform capability")
    TransformFactory(transform)


if __name__ == "__main__":
    main()
