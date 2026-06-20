#!/usr/bin/python3

import sys
import typing


def arch_recovery() -> None:
    if len(sys.argv) < 2:
        print("Error: No file provided")
        return

    filename = sys.argv[1]
    print(f"Accessing file {filename}")

    try:
        file_io: typing.IO = open(filename, "r")
        file_aux = file_io.read()
        print(f"{file_aux}", end="")
        file_io.close()

        tmp = ""
        for char in file_aux:
            if char == '\n':
                tmp += "#\n"
            else:
                tmp += char

        if len(file_aux) > 0 and file_aux[-1] != '\n':
            tmp += "#"

        print("--- New content ---")
        print(f"{tmp}")

        new_filename = input("Enter the name of the file "
                             "to save to (leave empty to cancel): ")

        if new_filename != "":
            file_io_write: typing.IO = open(new_filename, "w")
            file_io_write.write(tmp)
            file_io_write.close()
            print("File saved\n")
        else:
            print("Changes not saved\n")

    except FileNotFoundError as e:
        print(f"Error opening file {sys.argv[1]}: {e}")
    except PermissionError as e:
        print(f"Error opening file {sys.argv[1]}: {e}")


def main() -> None:
    print("=== Cyber Archives Recovery & Preservation")
    arch_recovery()


if __name__ == "__main__":
    main()
