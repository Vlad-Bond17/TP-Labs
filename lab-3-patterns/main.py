from singleton import GameConfig
from factory_method import PirateShipyard, RoyalShipyard
from abstract_factory import PirateFleetFactory, RoyalFleetFactory, Fleet
from builder import PirateShipBuilder, ShipDirector
 
 
def main():
    print("=== ПИРАТЫ КАРИБСКОГО МОРЯ ===")
 
    print("\n=== SINGLETON ===")
    config1 = GameConfig.get_instance()
    config2 = GameConfig.get_instance()
 
    config1.show()
    print("Это один объект:", config1 is config2)
 
    print("\n=== FACTORY METHOD ===")
    pirate_yard = PirateShipyard()
    royal_yard = RoyalShipyard()
 
    pirate_yard.launch_ship()
    royal_yard.launch_ship()
 
    print("\n=== ABSTRACT FACTORY ===")
    pirate_fleet = Fleet(PirateFleetFactory())
    royal_fleet = Fleet(RoyalFleetFactory())
 
    print("Пиратский флот:")
    pirate_fleet.show()
 
    print("\nКоролевский флот:")
    royal_fleet.show()
 
    print("\n=== BUILDER ===")
    builder = PirateShipBuilder()
    director = ShipDirector(builder)
 
    ship = director.construct()
    ship.show()
 
 
if __name__ == "__main__":
    main()

