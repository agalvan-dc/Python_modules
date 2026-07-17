#!/usr/bin/python3

from pydantic import BaseModel, Field, ValidationError  # type: ignore
from pydantic import model_validator  # type: ignore
from datetime import datetime
import enum
import json


class ContactType(str, enum.Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str | None = Field(max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode='after')
    def validate(self) -> 'AlienContact':
        if not self.contact_id.startswith('AC'):
            raise ValueError("Contact ID must start with 'AC'")
        if self.contact_type == "physical" and self.is_verified is False:
            raise ValueError("Pyshical contact reports must be verified")
        if self.contact_type == "telepathic" and self.witness_count < 3:
            raise ValueError("Telepathic contact "
                             "requires at least 3 witnesses")
        if self.signal_strength > 7.0 and self.message_received is None:
            raise ValueError("Strong signals (> 7.0) should include"
                             " received messages")
        return self


def test_dataset(filepath: str) -> None:
    with open(filepath, 'r', encoding='utf-8') as file:
        raw_data = json.load(file)

    for _, raw_contact in enumerate(raw_data):
        try:
            contact = AlienContact(**raw_contact)

            print("Valid contact report:")
            print(f"ID: {contact.contact_id}")

            print(f"Type: {contact.contact_type}")
            print(f"Location: {contact.location}")
            print(f"Signal: {contact.signal_strength}/10")
            print(f"Duration: {contact.duration_minutes} minutes")
            print(f"Witnesses: {contact.witness_count}")

            if contact.message_received:
                print(f"Message: '{contact.message_received}'")
            else:
                print("Message: None")
            print()
        except ValidationError as e:
            print("Expected validation error:")
            for error in e.errors():
                msg = error['msg'].replace('Value error, ', '')
                print(msg)
            print()


def main() -> None:
    print("Alien Contact Log Validation")
    print("======================================")
    test_dataset("generated_data/alien_contacts.json")
    print("======================================")
    test_dataset("generated_data/invalid_contacts.json")


if __name__ == "__main__":
    main()
