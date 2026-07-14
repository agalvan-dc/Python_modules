#!/usr/bin/python3

from abc import ABC, abstractmethod


class HealingCreature(ABC):
    def __init__(self, name: str, type: str) -> None:
        self._name = name
        self._type = type

    def describe(self) -> str:
        return f"{self._name} is a {self._type} type Creature"

    @abstractmethod
    def attack(self) -> str:
        pass

    @abstractmethod
    def heal(self) -> str:
        pass


class TransformingCreature(ABC):
    def __init__(self, name: str, type: str) -> None:
        self._name = name
        self._type = type
        self._is_transformed = False

    def describe(self) -> str:
        return f"{self._name} is a {self._type} type Creature"

    @abstractmethod
    def attack(self) -> str:
        pass

    @abstractmethod
    def transform(self) -> str:
        pass

    @abstractmethod
    def revert(self) -> str:
        pass


class Sproutling(HealingCreature):
    def __init__(self) -> None:
        super().__init__("Sproutling", "Grass")

    def attack(self) -> str:
        return "Sproutling uses Vine Whip!"

    def heal(self) -> str:
        return "Sproutling heals itself for a small amount!"


class Bloomelle(HealingCreature):
    def __init__(self) -> None:
        super().__init__("Bloomelle", "Grass/Fairy")

    def attack(self) -> str:
        return "Sproutling uses Petal Dance!"

    def heal(self) -> str:
        return "Bloomelle heals itself and others for a large amount"


class Shiftling(TransformingCreature):
    def __init__(self) -> None:
        super().__init__("Shiftling", "Normal")

    def attack(self) -> str:
        if self._is_transformed:
            return "Shiftling performs a boosted strike!"
        return "Shiftling attacks normally."

    def transform(self) -> str:
        self._is_transformed = True
        return "Shiftling shifts into a sharper form!"

    def revert(self) -> str:
        self._is_transformed = False
        return "Shiftling returns to normal."


class Morphagon(TransformingCreature):
    def __init__(self) -> None:
        super().__init__("Morphagon", "Normal/Dragon")

    def attack(self) -> str:
        if self._is_transformed:
            return "Morphagon unleashes a devastating morph strike!"
        return "Morphagon attacks normally."

    def transform(self) -> str:
        self._is_transformed = True
        return "Morphagon morphs into a dragonic battle form!"

    def revert(self) -> str:
        self._is_transformed = False
        return "Morphagon stabilizes its form"


class CreatureFactory(ABC):
    @abstractmethod
    def create_base() -> None:
        pass

    @abstractmethod
    def create_evolved() -> None:
        pass


class HealingFactory(CreatureFactory):
    def create_base(self) -> None:
        return Sproutling()

    def create_evolved(self) -> None:
        return Bloomelle()


class TransformingFactory(CreatureFactory):
    def create_base(self) -> None:
        return Shiftling()

    def create_evolved(self) -> None:
        return Morphagon()
