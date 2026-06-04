def ft_seed_inventory(seed_type: str, quantiy: int, unit: str) -> None:
    if unit == "paquets":
        print(f"{seed_type} seeds: {quantiy} {unit} available".capitalize())
    elif unit == "grams":
        print(f"{seed_type} seeds: {quantiy} {unit} total ".capitalize())
    elif unit == "area":
        print(f"{seed_type} seeds: covers"
              f"{quantiy} square meters".capitalize())
    else:
        print("Unknown unit type")
