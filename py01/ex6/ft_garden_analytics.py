#!/usr/bin/python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name

        self._height = 0.0
        self._days = 0

        self.set_height(height)
        self.set_age(age)

    def get_name(self) -> str:
        return self._name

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
        print(f"{self._name}:"
              f"{round(self._height, 1)}cm, {self._days} days old")

    def grow(self) -> None:
        self.set_height(self.get_height() + 0.8)

    def advance_age(self) -> None:
        self.set_age(self.get_age() + 1)


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str):
        super().__init__(self, name, height, age)
        self._color = color
        self._is_blooming = False

    def bloom(self) -> None:
        self.is_blooming = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if self._is_blooming:
            print(f"{self.get_name()} is blooming beautifully!")
        else:
            print(f"{self.get_name()} has not bloomed yet")


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float):
        super().__init__(self, name, height, age)
        self._trunk_diameter = trunk_diameter

    def is_producing_shade() -> bool:
        return True

    def produce_shade(self) -> None:
        if self.is_producing_shade():
            print(f"{self._name} now produces a shade of {self._height}"
                  f"cm long and {self._trunk_diameter}cm wide")
        else:
            print(f"{self._name} doesnt produce shade")

    def show(self):
        print("=== Tree")
        print(f"{self._name}: {self._height}cm, {self._age} days old")
        self.produce_shade()


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int,
                 harvest_season: str, nutritional_value: int):
        super().__init__(self, name, height, age)
        self._harvest_season = harvest_season
        self._nutritional_value = 0

    def grow(self) -> None:
        self.set_height(self.get_height() + 2.1)
        self._nutritional_value += 1

    def age(self) -> None:
        self.advance_age()
        self._nutritrional_value += 1

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self._harvest_season}")
        print(f"Nutritional value: {self._nutritional_value}")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()

    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()

    print("[asking the oak to produce shade]")
    oak.produce_shade()

    print("=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, "April")
    tomato.show()

    print("[make tomato grow and age for 20 days]")

    for _ in range(20):
        tomato.grow()
        tomato.age()
    tomato.show()
