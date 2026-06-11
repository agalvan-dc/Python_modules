#!/usr/bin/python3

class GardenError(Exception):
    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "The tomato plant is wilting!") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Not enough water in the tank!") -> None:
        super().__init__(message)


def garden_operations(operation_number: int) -> None:
    match operation_number:
        case 0:
            print("Testing PlantError...")
            raise PlantError()
        case 1:
            print("Testing WaterError...")
            raise WaterError()
        case 2:
            print("Testing catching all garden errors...")
            raise PlantError()
        case 3:
            raise WaterError()
        case _:
            return


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===")
    for i in range(2):
        try:
            garden_operations(i)
        except PlantError as e:
            print(f"Caught PlantError: {e.message}\n")
        except WaterError as e:
            print(f"Caught WaterError: {e.message}\n")
    for i in range(2, 4):
        try:
            garden_operations(i)
        except GardenError as e:
            print(f"Caught GardenError: {e.message}")

    print("\nAll custom error types work correctly!")
