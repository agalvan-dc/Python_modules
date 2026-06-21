#!/usr/bin/python3

import random


class Player:
    def __init__(self, name: str, achievements: set[str]):
        self._name = name
        self._achievements = achievements

    def show(self) -> None:
        print(f"Player {self._name}: {self._achievements} \n")


def gen_player_achievement() -> set[str]:
    achievement_list = [
        "Crafting Genius", "Strategist", "World Savior", "Speed Runner",
        "Survivor", "Master Explorer", "Treasure Hunter", "Unstoppable",
        "First Steps", "Collector Supreme", "Untouchable", "Sharp Mind",
        "Boss Slayer"]
    rand_num = random.randint(4, 11)
    return set(random.sample(achievement_list, rand_num))


def tracker_system(
    player1: Player, player2: Player,
        player3: Player, player4: Player) -> None:
    achievement_list = [
        "Crafting Genius", "Strategist", "World Savior", "Speed Runner",
        "Survivor", "Master Explorer", "Treasure Hunter", "Unstoppable",
        "First Steps", "Collector Supreme", "Untouchable", "Sharp Mind",
        "Boss Slayer"]
    all_achievements = set(achievement_list)

    print(f"All distinct achievements: {achievement_list}")

    common = player1._achievements.intersection(
        player2._achievements,
        player3._achievements,
        player4._achievements
    )
    print(f"\nCommon achievements: {common}")

    only_p1 = player1._achievements.difference(
        player2._achievements.union(player3._achievements,
                                    player4._achievements))
    only_p2 = player2._achievements.difference(
        player1._achievements.union(player3._achievements,
                                    player4._achievements))
    only_p3 = player3._achievements.difference(
        player1._achievements.union(player2._achievements,
                                    player4._achievements))
    only_p4 = player4._achievements.difference(
        player1._achievements.union(player2._achievements,
                                    player3._achievements))

    print(f"\nOnly {player1._name} has {only_p1}")
    print(f"Only {player2._name} has {only_p2}")
    print(f"Only {player3._name} has {only_p3}")
    print(f"Only {player4._name} has {only_p4}")

    print(f"\n{player1._name} is missing: "
          f"{all_achievements.difference(player1._achievements)}")
    print(f"{player2._name} is missing: "
          f"{all_achievements.difference(player2._achievements)}")
    print(f"{player3._name} is missing: "
          f"{all_achievements.difference(player3._achievements)}")
    print(f"{player4._name} is missing: "
          f"{all_achievements.difference(player4._achievements)}")


def gen_players() -> None:
    players = [
        Player("Alberto", gen_player_achievement()),
        Player("Carlos", gen_player_achievement()),
        Player("Juan", gen_player_achievement()),
        Player("Penjamin", gen_player_achievement())]

    for p in players:
        p.show()

    tracker_system(*players)


def main() -> None:
    print("=== Achievement Tracker System ===\n")
    gen_players()


if __name__ == "__main__":
    main()
