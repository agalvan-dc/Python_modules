#!/usr/bin/python3


def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return list(sorted(artifacts, key=lambda x: x['power'], reverse=True))


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda x: x['power'] > min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda x: "* " + x + " *", spells))


def mage_stats(mages: list[dict]) -> dict:
    return {'max_power': max(mages, key=lambda x: x['power']),
            'min_power': min(mages, key=lambda x: x['power']),
            'avg_power': round(sum(map(lambda x: x['power'],
                                       mages)) / len(mages), 2)}


def main() -> None:

    artifacts = [{'name': 'Lightning Rod', 'power': 107, 'type': 'weapon'},
                 {'name': 'Light Prism', 'power': 97, 'type': 'focus'},
                 {'name': 'Fire Staff', 'power': 102, 'type': 'accessory'},
                 {'name': 'Ice Wand', 'power': 105, 'type': 'accessory'}]

    mages = [{'name': 'Luna', 'power': 54, 'element': 'lightning'},
             {'name': 'Zara', 'power': 64, 'element': 'shadow'},
             {'name': 'Alex', 'power': 59, 'element': 'fire'},
             {'name': 'Kai', 'power': 93, 'element': 'lightning'},
             {'name': 'Rowan', 'power': 95, 'element': 'water'}]

    spells = ['earthquake', 'tornado', 'freeze', 'blizzard']

    print("=== Lambda Sanctum Test Data")

    print("\n Testing artifact sorter...")
    for art in artifact_sorter(artifacts):
        print(f"{art['name']} - ({art['power']} power)")

    print("\nTesting mage filter...")
    for power in power_filter(mages, 80):
        print(f"{power['name']} - {power['power']} power (over 80)")

    print("\nTesting spell transformer...")
    for spell in spell_transformer(spells):
        print(f"{spell}")

    print("\nTesting Mage Stats...")
    mage = mage_stats(mages)
    print(f"Max power: {mage['max_power']['name']} - "
          f"({mage['max_power']['power']})")
    print(f"Min power: {mage['min_power']['name']} "
          f"- ({mage['min_power']['power']})")
    print(f"Average Power: ({mage['avg_power']})")


if __name__ == "__main__":
    main()
