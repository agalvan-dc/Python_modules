def ft_plant_age() -> None:
    age = int(input("Enter day plant age in days: "))
    if age > 60:
        print("Plant ready to harvest!")
    else:
        print("Plant needs more time to grow.")
