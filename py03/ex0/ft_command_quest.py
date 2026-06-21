#!/usr/bin/python3
import sys


def show_data() -> None:
    print("=== Command Quest ===")
    n = len(sys.argv)
    print(f"Program name: {sys.argv[0]}")
    if len(sys.argv) > 1:
        print(f"Arguments received: {n - 1}")
    if n == 1:
        print("No arguments provided!")
    for i in range(1, n):
        print(f"Argument {i}: {sys.argv[i]}")
    print(f"Total arguments: {n}")


if __name__ == "__main__":
    show_data()
