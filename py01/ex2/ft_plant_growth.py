#!/usr/bin/python3

class Plant:
    def __init__(self, name, height, days):
        self.name = name
        self.height = height
        self.days = days

    def show(self):
        print(f"{self.name}: {round(self.height, 1)}cm, {self.days} days old")

    def grow(self):
        self.height += 0.8

    def age(self):
        self.days += 1


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")
    plant = Plant("Rose", 25, 30)
    for i in range(1, 8):
        plant.grow()
        plant.age()
        print(f"=== Day {i} ===")
        plant.show()
