#!/usr/bin/python3

from abc import ABC, abstractmethod


class BattleStrategy(ABC):
    @abstractmethod
    def act(self) -> None:
        pass

    def is_valid(self) -> bool:
        return False

class  NormalStrategy(BattleStrategy):


class AggresiveStrategy(BattleStrategy):


class DefensiveStrategy(BattleStrategy):