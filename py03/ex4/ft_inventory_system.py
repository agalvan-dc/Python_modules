#!/usr/bin/python3

import sys


class InventoryError(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(message)


def display_inventory(inventory: dict[str, int]) -> None:
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")

    total = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {total}")

    for item, valor in inventory.items():
        print(f"Item {item} represents {round((valor / total) * 100, 1)}%")


def inventory_ops() -> None:
    inventory = {}

    for arg in sys.argv[1:]:
        try:
            if ":" not in arg:
                raise InventoryError(f"invalid parameter '{arg}'")

            parts = arg.split(":")

            if parts[0] in inventory:
                print(f"Redundant item '{parts[0]}' - discarding")
            else:
                try:
                    inventory[parts[0]] = int(parts[1])
                except ValueError:
                    print(f"Quantity error for '{parts[0]}': invalid literal"
                          f" for int() with base 10: '{parts[1]}'")

        except InventoryError as e:
            print(f"Error - {e}")

    if inventory:
        display_inventory(inventory)

        items = list(inventory.keys())
        most = items[0]
        least = items[0]

        for item in items[1:]:
            if inventory[item] > inventory[most]:
                most = item
            if inventory[item] < inventory[least]:
                least = item

        print(f"Item most abundant: {most} with quantity {inventory[most]}")
        print(f"Item least abundant: {least} with quantity {inventory[least]}")

        inventory["magic_item"] = 1
        print(f"Updated inventory: {inventory}")


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory_ops()


if __name__ == "__main__":
    main()
