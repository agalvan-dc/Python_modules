#!/usr/bin/python3

from pydantic import BaseModel, Field, ValidationError  # type: ignore
from pydantic import model_validator  # type: ignore
from datetime import datetime
from enum import Enum
import json


class RankEnum(str, Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: RankEnum
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode='after')
    def validate(self) -> 'SpaceMission':
        if not self.mission_id.startswith('M'):
            raise ValueError("Mission id must start with 'M'")
        for member in self.crew:
            verify = False
            if member.rank == "commander" or member.rank == "captain":
                verify = True
                break
        if verify is False:
            raise ValueError("Mission must have at least a"
                             " commander or a captain")
        if self.duration_days > 365:
            mean = sum(member.years_experience for member in self.crew)
            if mean / len(self.crew) < 5:
                raise ValueError("Long missions (> 365 days) need 50% "
                                 "experienced crew (5+ years)")
        if any(member.is_active is False for member in self.crew):
            raise ValueError("All crew members need to be active")
        return self


def test_dataset(filepath: str) -> None:
    with open(filepath, 'r', encoding='utf-8') as file:
        raw_data = json.load(file)

    for _, raw_mission in enumerate(raw_data):
        try:
            mission = SpaceMission(**raw_mission)

            print("Valid mission report:")
            print(f"Type: {mission.mission_name}")

            print(f"ID: {mission.mission_id}")
            print(f"Destination: {mission.destination}")
            print(f"Duration: {mission.duration_days} days")
            print(f"Budget: ${mission.budget_millions}M")

            print(f"Crew size: {len(mission.crew)}")
            print("Crew members:")
            for crew_member in mission.crew:
                print(f"{crew_member.name} ({crew_member.rank})- "
                      f"{crew_member.specialization}")

            print()
        except ValidationError as e:
            print("Expected validation error:")
            for error in e.errors():
                msg = error['msg'].replace('Value error, ', '')
                print(msg)
            print()


def test_invalid():
    """Genera un archivo JSON con misiones inválidas y lo prueba"""

    invalid_missions = [
        {
            "mission_id": "Z_ALPHA_1",
            "mission_name": "Alpha Centauri Probe",
            "destination": "Alpha Centauri",
            "launch_date": "2026-10-12T00:00:00",
            "duration_days": 100,
            "budget_millions": 500.0,
            "crew": [
                {"member_id": "CM001", "name": "John Shepard",
                 "rank": "commander", "age": 40, "specialization": "Pilot",
                 "years_experience": 15, "is_active": True}
            ]
        },

        {
            "mission_id": "M_BETA_2",
            "mission_name": "Beta Research",
            "destination": "Mars",
            "launch_date": "2026-11-15T00:00:00",
            "duration_days": 50,
            "budget_millions": 300.0,
            "crew": [
                {"member_id": "CM002", "name": "Kaidan Alenko",
                 "rank": "lieutenant", "age": 32, "specialization": "Security",
                 "years_experience": 8, "is_active": True},
                {"member_id": "CM003", "name": "Ashley Williams",
                 "rank": "cadet", "age": 22, "specialization": "Engineering",
                 "years_experience": 1, "is_active": True}
            ]
        },

        {
            "mission_id": "M_GAMMA_3",
            "mission_name": "Deep Space Exploration",
            "destination": "Europa",
            "launch_date": "2027-01-01T00:00:00",
            "duration_days": 800,
            "budget_millions": 1500.0,
            "crew": [
                {"member_id": "CM004", "name": "David Anderson",
                 "rank": "captain", "age": 45, "specialization": "Command",
                 "years_experience": 10, "is_active": True},
                {"member_id": "CM005", "name": "Garrus Vakarian",
                 "rank": "cadet", "age": 20, "specialization": "Weapons",
                 "years_experience": 1, "is_active": True},
                {"member_id": "CM006", "name": "Tali Zorah", "rank": "cadet",
                 "age": 19, "specialization": "Mechanic",
                 "years_experience": 0, "is_active": True}
            ]
        },

        {
            "mission_id": "M_DELTA_4",
            "mission_name": "Lunar Base Setup",
            "destination": "Moon",
            "launch_date": "2026-12-01T00:00:00",
            "duration_days": 30,
            "budget_millions": 150.0,
            "crew": [
                {"member_id": "CM007", "name": "Liara T'Soni",
                 "rank": "commander", "age": 35, "specialization": "Science",
                 "years_experience": 12, "is_active": False}
            ]
        },

        {
            "mission_id": "M_1",
            "mission_name": "X",
            "destination": "Titan",
            "launch_date": "2026-12-01T00:00:00",
            "duration_days": 5000,
            "budget_millions": 99999.0,
            "crew": [
                {
                    "member_id": "C",
                    "name": "A",
                    "rank": "admiral",
                    "age": 12,
                    "specialization": "AI",
                    "years_experience": 60,
                    "is_active": True
                }
            ]
        }
    ]

    filepath = "invalid_missions_test.json"
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(invalid_missions, f, indent=4)

    test_dataset(filepath)


def main() -> None:
    print("Space Mission Crew Validation")
    print("======================================")
    test_dataset("generated_data/space_missions.json")
    print("======================================")
    test_invalid()


if __name__ == "__main__":
    main()
