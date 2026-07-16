#!/usr/bin/python3

from pydantic import Basemodel, Field, model_validator
from datetime import datetime
import data_generator


class SpaceStation(Basemodel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime = Field()
    is_operational: bool = Field(default=True)
    notes: str | None = Field(max_length=200)


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")


if __name__ == "__main__":
    main()
