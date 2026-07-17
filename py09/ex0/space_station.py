#!/usr/bin/python3

from pydantic import BaseModel, Field, ValidationError  # type: ignore
from datetime import datetime
import json


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: str | None = Field(max_length=200)


def test_dataset(filepath: str) -> None:
    with open(filepath, 'r', encoding='utf-8') as file:
        raw_data = json.load(file)

    for _, raw_station in enumerate(raw_data):
        try:
            station = SpaceStation(**raw_station)
            print(f"ID: {station.station_id}")

            print(f"Name: {station.name}")
            print(f"Crew Size: {station.crew_size}")
            print(f"Power Level: {station.power_level}/100")
            print(f"Oxygen Level: {station.oxygen_level}%")
            print(f"Last maintenance {station.last_maintenance}")
            if station.notes:
                print(f"Message: '{station.notes}'")
            else:
                print("Message: None")
            print()
        except ValidationError as e:
            print(f"{e}")
        print()


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")
    test_dataset("generated_data/space_stations.json")
    print("Expected validation error:")
    print("========================================")
    test_dataset("generated_data/invalid_stations.json")


if __name__ == "__main__":
    main()
