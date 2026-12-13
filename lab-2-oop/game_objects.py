from abc import ABC, abstractmethod
 
from interfaces import Attacker, Moveable
 
class GameObject(ABC):
    def __init__(self, obj_id, name, x, y):
        self._id = obj_id
        self._name = name
        self._x = x
        self._y = y
 
    def getId(self):
        return self._id
 
    def getName(self):
        return self._name
 
    def getX(self):
        return self._x
 
    def getY(self):
        return self._y
 
    @abstractmethod
    def get_type(self):
        pass

class Unit(GameObject):
    def __init__(self, obj_id, name, x, y, hp):
        super().__init__(obj_id, name, x, y)
        self._hp = hp
 
    def isAlive(self):
        return self._hp > 0
 
    def getHp(self):
        return self._hp
 
    def receiveDamage(self, damage):
        if damage < 0:
            raise ValueError("Урон не может быть отрицательным")
 
        self._hp = max(0, self._hp - damage)

class Building(GameObject):
    def __init__(self, obj_id, name, x, y, built=False):
        super().__init__(obj_id, name, x, y)
        self._built = built
 
    def isBuilt(self):
        return self._built
 
    def build(self):
        self._built = True
        print(f"{self._name}: строительство завершено")


class Archer(Unit, Attacker, Moveable):
    ATTACK_DAMAGE = 18.0
    ATTACK_RANGE = 4
 
    def get_type(self):
        return "Пиратский лучник"
 
    def attack(self, unit):
        distance = abs(self.getX() - unit.getX()) + abs(self.getY() - unit.getY())
 
        if distance > self.ATTACK_RANGE:
            print(f"{self.getName()} не достаёт до цели!")
            return
 
        unit.receiveDamage(self.ATTACK_DAMAGE)
        print(f"{self.getName()} атакует {unit.getName()}! Урон: {self.ATTACK_DAMAGE}")
 
    def move(self, new_x, new_y):
        print(f"{self.getName()} перемещается в ({new_x}, {new_y})")
        self._x = new_x
        self._y = new_y


class Fort(Building, Attacker):
    ATTACK_DAMAGE = 45.0
    ATTACK_RANGE = 9
 
    def get_type(self):
        return "Пиратская крепость"
 
    def attack(self, unit):
        if not self.isBuilt():
            print(f"{self.getName()} ещё не построена!")
            return
 
        distance = abs(self.getX() - unit.getX()) + abs(self.getY() - unit.getY())
 
        if distance > self.ATTACK_RANGE:
            print(f"{unit.getName()} вне радиуса обстрела!")
            return
 
        unit.receiveDamage(self.ATTACK_DAMAGE)
        print(f"{self.getName()} открывает огонь из пушек! Урон: {self.ATTACK_DAMAGE}")

class MobileHouse(Building, Moveable):
    def get_type(self):
        return "Пиратский дом на колёсах"
 
    def move(self, new_x, new_y):
        if not self.isBuilt():
            print(f"{self.getName()} ещё не построен и не может двигаться!")
            return
 
        print(f"{self.getName()} перемещается в ({new_x}, {new_y})")
        self._x = new_x
        self._y = new_y