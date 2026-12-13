from abc import ABC, abstractmethod
 
 
class Warship:
    def __init__(self):
        self.name = None
        self.hull = None
        self.sails = None
        self.cannons = 0
        self.crew = 0
 
    def show(self):
        print(f"Название: {self.name}")
        print(f"Корпус: {self.hull}")
        print(f"Паруса: {self.sails}")
        print(f"Пушки: {self.cannons}")
        print(f"Экипаж: {self.crew}")
 
 
class ShipBuilder(ABC):
    @abstractmethod
    def build_name(self):
        pass
 
    @abstractmethod
    def build_hull(self):
        pass
 
    @abstractmethod
    def build_sails(self):
        pass
 
    @abstractmethod
    def build_cannons(self):
        pass
 
    @abstractmethod
    def build_crew(self):
        pass
 
    @abstractmethod
    def get_result(self):
        pass
 
 
class PirateShipBuilder(ShipBuilder):
    def __init__(self):
        self.ship = Warship()
 
    def build_name(self):
        self.ship.name = "Чёрная жемчужина"
 
    def build_hull(self):
        self.ship.hull = "Укреплённый деревянный корпус"
 
    def build_sails(self):
        self.ship.sails = "Чёрные паруса"
 
    def build_cannons(self):
        self.ship.cannons = 24
 
    def build_crew(self):
        self.ship.crew = 50
 
    def get_result(self):
        return self.ship
 
 
class ShipDirector:
    def __init__(self, builder):
        self.builder = builder
 
    def construct(self):
        self.builder.build_name()
        self.builder.build_hull()
        self.builder.build_sails()
        self.builder.build_cannons()
        self.builder.build_crew()
        return self.builder.get_result()

