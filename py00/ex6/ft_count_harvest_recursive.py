def ft_recursion(days: int, i: int) -> None:
    if i <= days:
        print(f"Day {i}")
        ft_recursion(days, i + 1)


def ft_count_recursive() -> None:
    days = int(input("Days until harvest: "))
    ft_recursion(days, 1)
    print("Harvest time!")
