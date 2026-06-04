#!/usr/bin/python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name

        self._height = 0.0
        self._days = 0

        self.set_height(height)
        self.set_age(age)

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float):
        if height < 0:
            raise ValueError("Height cant be negative")
        else:
            self._height = height

    def set_age(self, age: int):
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
