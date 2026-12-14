from abc import ABC, abstractmethod
 
class Movement(ABC):
    @abstractmethod
    def move(self):
        pass
 
class WindMovement(Movement):
    def move(self):
        print("Корабль движется благодаря попутному ветру")
 
class MagicMovement(Movement):
    def move(self):
        print("Корабль движется благодаря Калипсо")
 
class Ship(ABC):
    def __init__(self, movement):
        self.movement=movement

    @abstractmethod
    def sail(self):
        pass
    def set_movement(self, movement):
        self.movement=movement
 

class BlackPearl(Ship):
    def sail(self):
        print("Чёрная Жемчужина выходит в море!")
        self.movement.move()
class FlyingDutchman(Ship):
    def sail(self):
        print("Летучий Голландец появляется из глубин!")
        self.movement.move()


