#!/usr/bin/python3

import ex2


def battle(opponents: list[tuple[ex2.CreatureFactory,
                                 ex2.BattleStrategy]]) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")

    for i in range(len(opponents)):
        for j in range(i + 1, len(opponents)):
            fac1, strat1 = opponents[i]
            fac2, strat2 = opponents[j]

            c1 = fac1.create_base()
            c2 = fac2.create_base()

            print("* Battle *")
            print(c1.describe())
            print("vs.")
            print(c2.describe())
            print("now fight!")

            try:

                strat1.act(c1)
                strat2.act(c2)
            except Exception as e:
                print(f"Battle error, aborting tournament: {e}")
                return


def main() -> None:
    flame = ex2.FlameFactory()
    aqua = ex2.AquaFactory()
    heal = ex2.HealingCreatureFactory()
    transform = ex2.TransformingCreatureFactory()

    strat1 = ex2.NormalStrategy()
    strat2 = ex2.AggressiveStrategy()
    strat3 = ex2.DefensiveStrategy()

    print("Tournament 0 (basic)")
    print("[ (Flameling+Normal), (Healing+Defensive) ]")
    battle([(flame, strat1), (heal, strat3)])

    print("Tournament 1 (error)")
    print("[ (Flameling+Aggressive), (Healing+Defensive) ]")
    battle([(flame, strat2), (heal, strat3)])

    print("Tournament 2 (multiple)")
    print("[ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
    battle([(aqua, strat1), (heal, strat3), (transform, strat2)])


if __name__ == "__main__":
    main()
