from abc import ABC, abstractmethod
 
 
class Ship(ABC):
    @abstractmethod
    def describe(self):
        pass
 
 
class Weapon(ABC):
    @abstractmethod
    def use(self):
        pass
 
 
class PirateShip(Ship):
    def describe(self):
        print("Пиратский корабль Чёрная жемчужина")
 
 
class PirateCannon(Weapon):
    def use(self):
        print("Пиратская пушка открывает огонь!")
 
 
class RoyalShip(Ship):
    def describe(self):
        print("Королевский военный корабль")
 
 
class RoyalCannon(Weapon):
    def use(self):
        print("Королевская пушка открывает огонь!")
 
 
class FleetFactory(ABC):
    @abstractmethod
    def create_ship(self):
        pass
 
    @abstractmethod
    def create_weapon(self):
        pass
 
 
class PirateFleetFactory(FleetFactory):
    def create_ship(self):
        return PirateShip()
 
    def create_weapon(self):
        return PirateCannon()
 
 
class RoyalFleetFactory(FleetFactory):
    def create_ship(self):
        return RoyalShip()
 
    def create_weapon(self):
        return RoyalCannon()
 
 
class Fleet:
    def __init__(self, factory):
        self.ship = factory.create_ship()
        self.weapon = factory.create_weapon()
 
    def show(self):
        self.ship.describe()
        self.weapon.use()