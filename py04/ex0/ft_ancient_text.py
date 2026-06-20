#!/usr/bin/python3

import sys
from typing import io


def arch_recovery() -> None:
    print(f"Accessing file {sys.argv[1]}")
    try:
        open(sys.argv[1], "r")
        for line in sys.argv[1]:
            print(f"{io.read(sys.argv[1]).strip()}")
        io.close(sys.argv[1])
    except FileNotFoundError as e:
        print(f"Error opening file {sys.argv[1]}: {e}")
    except PermissionError as e:
        print(f"Error opening file {sys.argv[1]}: {e}")


def main() -> None:
    print("=== Cyber Archives Recovery ===")
    arch_recovery()


if __name__ == "__main__":
    main()
