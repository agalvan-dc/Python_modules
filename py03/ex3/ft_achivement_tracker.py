#!/usr/bin/python3

import random


class Player:
    def __init__(self, name: str, achivements: set[str]):
        self._name = name
        self._achivements = achivements

    def show(self) -> None:
        print(f"Player {self._name}: {self._achivements} \n")


def gen_player_achivement() -> set[str]:
    achivement_list = ["Crafting Genius", "Strategist",
                       "World Savior", "Speed Runner", "Survivor",
                       "Master Explorer", "Treasure Hunter", "Unstoppable",
                       "First Steps", "Collector Superme", "Untochable",
                       "Sharp Mind", "Boss Slayer"]
    rand_num = random.randint(4, 11)
    return set(random.sample(achivement_list, rand_num))


def tracker_system(player1: Player, player2: Player,
                   player3: Player, player4: Player) -> None:
    achivement_list = ["Crafting Genius", "Strategist",
                       "World Savior", "Speed Runner", "Survivor",
                       "Master Explorer", "Treasure Hunter", "Unstoppable",
                       "First Steps", "Collector Superme", "Untochable",
                       "Sharp Mind", "Boss Slayer"]

    print(f"All distinct achivements: {achivement_list}")

    print(f"\nCommon achivements: {set.intersection(player1._achivements,
                                                    player2._achivements,
                                                    player3._achivements,
                                                    player4._achivements)}")
    print(f"\nOnly {player1._name} has {set.difference(player1._achivements,
                                        set.union(player2._achivements,
                                                  player3._achivements,
                                                  player4._achivements))})")
    print(f"\nOnly {player2._name} has {set.difference(player2._achivements,
                                        set.union(player1._achivements,
                                                  player3._achivements,
                                                  player4._achivements))})")
    print(f"\nOnly {player3._name} has {set.difference(player3._achivements,
                                        set.union(player2._achivements,
                                                  player1._achivements,
                                                  player4._achivements))})")
    print(f"\nOnly {player4._name} has {set.difference(player4._achivements,
                                        set.union(player2._achivements,
                                                  player3._achivements,
                                                  player1._achivements))})")
    print(f"\n{player1._name} is missing: {set.difference(
        set(achivement_list), player1._achivements)}")
    print(f"{player2._name} is missing: {set.difference(
        set(achivement_list), player2._achivements)}")
    print(f"{player3._name} is missing: {set.difference(
        set(achivement_list), player3._achivements)}")
    print(f"{player4._name} is missing: {set.difference(
        set(achivement_list), player4._achivements)}")


def gen_players() -> None:
    players = [Player("Alberto", gen_player_achivement()),
               Player("Carlos", gen_player_achivement()),
               Player("Juan", gen_player_achivement()),
               Player("Penjamin", gen_player_achivement())]

    for p in players:
        p.show()

    tracker_system(*players)


def main() -> None:
    print("=== Achivement Tracker System ===\n")
    gen_players()


if __name__ == "__main__":
    main()
