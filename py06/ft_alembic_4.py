#!/usr/bin/python3

import alchemy


def main() -> None:
    print("=== Alembic 4 ===")
    print("Accessing the alchemy using 'import alchemy' ")
    print(f"Testing create_air: {alchemy.create_air()}")
    print("Now show that not all funcionts can be reached")
    print("This will raise an exception!")
    try:
        print(f"{alchemy.create_earth()}")  # type: ignore
    except Exception as e:
        print(f"Testing the hidden create_earth: {e}")


if __name__ == "__main__":
    main()
