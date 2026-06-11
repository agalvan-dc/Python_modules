#!/usr/bin/python3


class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._nest = self.Nest(0, 0, 0)

        self._height = 0.0
        self._age = 0

        self.set_height(height if height is not None else 0.0)
        self.set_age(age if age is not None else 0)

    def get_name(self) -> str:
        return self._name

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float) -> None:
        if height < 0:
            raise ValueError("Height can't be negative")
        self._height = height

    def set_age(self, age: int) -> None:
        if age < 0:
            raise ValueError("Age can't be negative")
        self._age = age

    def show(self) -> None:
        self._nest._num_show += 1
        print(f"{self._name}: {round(self._height, 1)}cm, "
              f"{self._age} days old")

    def grow(self) -> None:
        self.set_height(self.get_height() + 0.8)
        self._nest._num_grow += 1

    def advance_age(self) -> None:
        self._nest._num_age += 1
        self.set_age(self.get_age() + 1)

    @staticmethod
    def age_check(age: int) -> bool:
        return age > 365

    @classmethod
    def anonymous_plant(cls, name: str = "Unknown Plant",
                        height: float = 0, age: int = 0) -> "Plant":
        return cls(name=name, height=height, age=age)

    class Nest:
        def __init__(self, num_grow: int, num_age: int, num_show: int) -> None:
            self._num_grow = num_grow
            self._num_age = num_age
            self._num_show = num_show
            self._num_produce_shade = 0

        def num_calls_grow(self) -> None:
            print(f"Stats: {self._num_grow} grow, {self._num_show} show,"
                  f"{self._num_age} age")


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._color = color
        self._is_blooming = False

    def bloom(self) -> None:
        self._is_blooming = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if self._is_blooming:
            print(f"{self.get_name()} is blooming beautifully!")
        else:
            print(f"{self.get_name()} has not bloomed yet")


class Tree(Plant):
    def __init__(self, name: str, height: float,
                 age: int, trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter

    def is_producing_shade(self) -> bool:
        return True

    def produce_shade(self) -> None:
        self._nest._num_produce_shade += 1
        if self.is_producing_shade():
            print(f"{self._name} now produces a shade of "
                  f"{round(self._height, 1)}cm long and "
                  f"{self._trunk_diameter}cm wide")
        else:
            print(f"{self._name} doesn't produce shade")

    def show(self) -> None:
        super().show()
        print(f"{self._nest._num_produce_shade} shade calls")
        self.produce_shade()


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int,
                 harvest_season: str, nutritional_value: int) -> None:
        super().__init__(name, height, age)
        self._harvest_season = harvest_season
        self._nutritional_value = nutritional_value

    def grow(self) -> None:
        self.set_height(self.get_height() + 2.1)
        self._nest._num_grow += 1
        self._nutritional_value += 1

    def advance_age(self) -> None:
        super().advance_age()
        self._nutritional_value += 1

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self._harvest_season}")
        print(f"Nutritional value: {self._nutritional_value}")


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str,
                 is_blooming: bool, seeds: int) -> None:
        super().__init__(name, height, age, color)
        self._is_blooming = is_blooming
        self._seeds = seeds

    def show(self) -> None:
        super().show()
        if self._is_blooming:
            self._seeds = 42
        print(f"Seeds: {self._seeds}")


def ft_display_stats(plant: Plant) -> None:
    plant._nest.num_calls_grow()


if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    print("\n=== Flower ===")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()

    print("\n[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    print("\n=== Tree ===")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()

    print("\n=== Vegetable ===")
    tomato = Vegetable("Tomato", 5.0, 10, "April", 10)
    tomato.show()

    print("\n[make tomato grow and age for 20 days]")
    for _ in range(20):
        tomato.grow()
        tomato.advance_age()
    tomato.show()

    print("\n=== Anonymous Plant Factory Example ===")
    mystery = Plant.anonymous_plant()
    mystery.show()
