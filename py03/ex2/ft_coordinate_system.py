#!/usr/bin/python3

import math


def parse_coordinates(parts: list[str]) -> tuple[float, float, float] | None:
    try:
        x = float(parts[0].strip())
        try:
            y = float(parts[1].strip())
            try:
                z = float(parts[2].strip())
                return (x, y, z)
            except ValueError as e:
                print(f"Error on parameter '{parts[2].strip()}': {e}")
        except ValueError as e:
            print(f"Error on parameter '{parts[1].strip()}': {e}")
    except ValueError as e:
        print(f"Error on parameter '{parts[0].strip()}': {e}")
    return None


def get_player_pos() -> tuple[float, float, float]:
    result = None
    while result is None:
        pos = input("Enter new coordinates as floats in format 'x,y,z': ")
        parts = pos.split(",")
        if len(parts) != 3:
            print("Invalid syntax")
        else:
            result = parse_coordinates(parts)
    return result


def dist_to_center(coor: tuple[float, float, float]) -> float:
    return round(
        math.sqrt((coor[0] ** 2) + (coor[1] ** 2) + (coor[2] ** 2)), 4
    )


def dist_between_points(
    coor1: tuple[float, float, float], coor2: tuple[float, float, float]
) -> float:
    return round(
        math.sqrt(
            (coor1[0] - coor2[0]) ** 2
            + (coor1[1] - coor2[1]) ** 2
            + (coor1[2] - coor2[2]) ** 2), 4,)


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")

    print("Get a first set of coordinates")
    coordinates1 = get_player_pos()
    print(f"Got a first tuple: {coordinates1}")
    print(
        f"It includes: X={coordinates1[0]}, "
        f"Y={coordinates1[1]}, Z={coordinates1[2]}"
    )
    print(f"Distance to center: {dist_to_center(coordinates1)}")

    print("\nGet a second set of coordinates")
    coordinates2 = get_player_pos()

    print(
        f"\nDistance between the 2 sets of coordinates: "
        f"{dist_between_points(coordinates1, coordinates2)}")
