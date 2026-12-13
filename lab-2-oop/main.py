from game_objects import Archer, Fort, MobileHouse
 
 
def main():
    print("=== Пираты Карибского моря ===")
 
    archer = Archer(1, "Джек", 0, 0, 100)
    enemy = Archer(2, "Противник", 2, 1, 80)
 
    fort = Fort(3, "Порт-Ройял", 4, 4)
    house = MobileHouse(4, "Дом контрабандистов", 9, 9)
 
    print("\n=== Перемещение ===")
    archer.move(1, 1)
    house.move(10, 9)
 
    print("\n=== Атака ===")
    archer.attack(enemy)
    print("Здоровье противника:", enemy.getHp())
 
    fort.attack(enemy)
 
    print("\n=== Строительство ===")
    fort.build()
    house.build()
 
    print("\n=== Повторная атака и перемещение ===")
    fort.attack(enemy)
    house.move(11, 9)

    print("\n=== Демонстрация полиморфизма ===")
 
    demo_target = Archer(5, "Вражеский пират", 2, 1, 100)
 
    attackers = [archer, fort]
    moveables = [archer, house]
 
    print("\nОбъекты, способные атаковать:")
    for attacker in attackers:
        attacker.attack(demo_target)
 
    print("\nОбъекты, способные перемещаться:")
    for movable in moveables:
        movable.move(movable.getX() + 1, movable.getY())
 
    print("\nЗдоровье вражеского пирата:", demo_target.getHp())

 
    print("\n=== Итог ===")
    print("Противник жив:", enemy.isAlive())
    print("Здоровье противника:", enemy.getHp())
 
    print("\n=== Проверка граничных случаев ===")
 
    test_unit = Archer(6, "Тестовый пират", 0, 0, 30)
 
    print("Начальное здоровье:", test_unit.getHp())
 
    test_unit.receiveDamage(30)
    print("После получения 30 урона:", test_unit.getHp())
    print("Юнит жив:", test_unit.isAlive())
 
    test_unit.receiveDamage(50)
    print("После дополнительного урона:", test_unit.getHp())
 
    try:
        test_unit.receiveDamage(-10)
    except ValueError as error:
        print("Отрицательный урон отклонён:", error)
if __name__ == "__main__":
    main()


