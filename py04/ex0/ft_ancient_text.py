#!/usr/bin/python3

import sys
import typing


def arch_recovery() -> None:
    if len(sys.argv) < 2:
        print("Error: No file provided")
        return
    filename = sys.argv[1]
    print(f"Accessing file {sys.argv[1]}")
    try:
        file_io: typing.IO = open(filename, "r")
        print(file_io.read(), end="")
        file_io.close()
    except FileNotFoundError as e:
        print(f"Error opening file {sys.argv[1]}: {e}")
    except PermissionError as e:
        print(f"Error opening file {sys.argv[1]}: {e}")


def main() -> None:
    print("=== Cyber Archives Recovery ===")
    arch_recovery()


if __name__ == "__main__":
    main()
