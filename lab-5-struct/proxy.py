from abc import ABC, abstractmethod
 
class Chest(ABC):
    @abstractmethod
    def open(self, key):
         pass
 
class DavyJonesChest(Chest):
    def open(self, key):
        print("Сундук открыт! Внутри сердце Дейви Джонса")
 
class ChestProxy(Chest):
    def __init__(self):
        self.chest= DavyJonesChest()
        self.correct_key= "DavyJonesKey"
    def open(self, key):
        if key == self.correct_key:
            self.chest.open(key)
        else:
            print("Доступ запрещён! Ключ не подходит")