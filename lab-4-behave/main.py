from strategy import PirateShip, AggressiveStrategy, DefensiveStrategy
from respons_chain import Request, RequestType, SupplyHandler, RepairHandler, CombatHandler
from iterator import TreasureCollection
 
def main():
    print("| ПОВЕДЕНЧЕСКИЕ ПАТТЕРНЫ |")
 
    print("\n STRATEGY ")
    ship = PirateShip(AggressiveStrategy())
    ship.fight()
    ship.set_strategy(DefensiveStrategy())
    ship.fight()
 
    print("\n CHAIN OF RESPONSIBILITY ")
    supplies = SupplyHandler()
    repair = RepairHandler()
    combat = CombatHandler()
 
    supplies.set_next(repair).set_next(combat)
    supplies.handle(Request(RequestType.SUPPLIES))
    supplies.handle(Request(RequestType.REPAIR))
    supplies.handle(Request(RequestType.COMBAT))
 
    print("\nПроверка необработанного запроса:")
    supplies.handle(Request("unknown"))
 
    print("\n ITERATOR ")
    treasures = TreasureCollection()
    treasures.add("Золотые монеты")
    treasures.add("Древняя  карта")
    treasures.add("Драгоценности")
 
    iterator = treasures.create_iterator()
 
    while iterator.has_next():
        print("Найдено:", iterator.next())
 
if __name__ == "__main__":
     main()

