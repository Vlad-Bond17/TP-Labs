from abc import ABC, abstractmethod
 
class BattleStrategy(ABC):
    @abstractmethod
    def execute(self):
        pass
 
class AggressiveStrategy(BattleStrategy):
    def execute(self):
        print("Корабль идет в атаку!")
 
class DefensiveStrategy(BattleStrategy):
    def execute(self):
        print("Корабль держит оборону!")
 
 
class PirateShip:
    def __init__(self, strategy):
        self.strategy = strategy
    def set_strategy(self, strategy):
        self.strategy =strategy
    def fight(self):
        self.strategy.execute()
