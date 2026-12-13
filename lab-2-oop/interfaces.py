from abc import ABC, abstractmethod
 
 
class Attacker(ABC):
    @abstractmethod
    def attack(self, unit):
        pass
 
 
class Moveable(ABC):
    @abstractmethod
    def move(self, x, y):
        pass