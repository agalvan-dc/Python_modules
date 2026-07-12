#!/usr/bin/python3

import alchemy.transmutation


def main() -> None:
    spell = alchemy.transmutation.recipes.lead_to_gold()
    print("=== Transmutation 1 ===")
    print("Import transmutation module directly")
    print(f"Testing lead to gold: {spell}")


if __name__ == "__main__":
    main()
