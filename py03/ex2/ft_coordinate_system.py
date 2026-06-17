#!/usr/bin/python3

import math


def get_player_pos() -> tuple[float, float, float]:
    try:
        pos = input("Enter coordinates in format 'x,y,z': ")
        x, y, z = pos.split(",")
        return (float(x), float(y), float(z))
    except ValueError as e:
        if "not enough values" in str(e) or "too many values" in str(e):
            print("Invalid syntax")
        else:
            bad = str(e).split("'")[1]
            print(f"Error on parameter '{bad}': {e}")
        return (0, 0, 0)


def dist_to_center(coor: tuple[float, float, float]) -> float:
    return math.sqrt((coor[0]**2) + (coor[1]**2) + (coor[2]**2))


def dist_between_points(coor: tuple[float, float, float],
                        coor2: tuple[float, float, float]) -> float:
    return math.sqrt((coor[0] - coor2[0])**2 +
                     (coor[1] - coor2[1])**2 + (coor[2] - coor2[2])**2)


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinates")
    coordinates = get_player_pos()
    print(f"Distance to center: {dist_to_center(coordinates)}")
    print("Get a second set of coordinates")
    coordinates2 = get_player_pos()
    print(f"Distance to center: {dist_to_center(coordinates2)}")
    print(f"Distance between the 2 sets of coordinates: "
          f"{dist_between_points(coordinates, coordinates2)}")
