from abc import ABC, abstractmethod
 
 
class Ship(ABC):
    @abstractmethod
    def sail(self):
        pass
 
 
class PirateShip(Ship):
    def sail(self):
        print("Пиратский корабль выходит в море!")
 
 
class RoyalShip(Ship):
    def sail(self):
        print("Королевский корабль отправляется в плавание!")
 
 
class Shipyard(ABC):
    @abstractmethod
    def create_ship(self):
        pass
 
    def launch_ship(self):
        ship = self.create_ship()
        ship.sail()
 
 
class PirateShipyard(Shipyard):
    def create_ship(self):
        return PirateShip()
 
 
class RoyalShipyard(Shipyard):
    def create_ship(self):
        return RoyalShip()