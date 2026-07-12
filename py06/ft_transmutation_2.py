#!/usr/bin/python3

import alchemy


def main() -> None:
    spell = alchemy.transmutation.recipes.lead_to_gold()
    print("=== Transmutation 2 ===")
    print("Import alchemy module only")
    print(f"Testing lead to gold: {spell}")


if __name__ == "__main__":
    main()
