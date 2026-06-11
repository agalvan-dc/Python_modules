#!/usr/bin/python3

class Plant:
    def __init__(self, name: str, height: float, age: int):
        self._name = name

        self._height = 0.0
        self._days = 0

        self.set_height(height)
        self.set_age(age)

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float) -> None:
        if height < 0:
            raise ValueError("Height cant be negative")
        else:
            self._height = height

    def set_age(self, age: int) -> None:
        if age < 0:
            raise ValueError("Age cant be negative")
        else:
            self._age = age

    def show(self) -> None:
        print(f"{self._name}: {round(self._height, 1)}cm,"
              f"{self._days} days old")

    def grow(self) -> None:
        self.set_height(self.get_height() + 0.8)

    def advance_age(self) -> None:
        self.set_age(self.get_age() + 1)


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    print(f"Plant created: {rose._name}: {round(rose._height, 1)}cm, "
          f"{rose._age} days old")
    rose.set_height(25.0)
    print(f"Height updated: {int(rose._height)}cm")
    rose.set_age(30)
    print(f"Age updated: {rose._age} days")
    try:
        rose.set_height(-5.0)
    except ValueError:
        print(f"{rose._name}: Error, height can't be negative")
        print("Height update rejected")
    try:
        rose.set_age(-1)
    except ValueError:
        print(f"{rose._name}: Error, age can't be negative")
        print("Age update rejected")
    print(f"Current state: {rose._name}: {round(rose._height, 1)}cm, "
          f"{rose._age} days old")
