#!/usr/bin/python3

import random


def create_dictionary(items_list: list[str]) -> None:

    score_dict = {item: random.randint(10, 2000) for item in items_list}
    print(f"Score dict: {score_dict}")

    if not score_dict:
        print("The list is empty!")
        return

    avg_score = round(sum(score_dict.values()) / len(score_dict), 2)
    print(f"Score Average: {avg_score}")

    above_average_dict = {key: value for key, value in
                          score_dict.items() if value > avg_score}
    print(f"High Scores: {above_average_dict}")


def comp_list() -> None:
    names = ["caperale", "Albrodri", "stelescu", "salonso", "agalvan",
             "Aarellan", "Galfonso", "Yoben-ch"]
    list_comprehension = [name.capitalize() for name in names]
    list_comprehension2 = [name for name in names
                           if name == name.capitalize()]

    print(f"Initial list of players: {names}")
    print(f"Now list with capitalized names: {list_comprehension}")
    print(f"Now list with capitalized names only: {list_comprehension2}\n")
    create_dictionary(list_comprehension)


def main() -> None:
    print("=== Game Data Alchemist ===")
    comp_list()


if __name__ == "__main__":
    main()
