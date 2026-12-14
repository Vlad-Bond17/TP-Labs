from abc import ABC, abstractmethod
 
class Iterator(ABC):
    @abstractmethod
    def has_next(self):
        pass
    @abstractmethod
    def next(self):
        pass
 
class TreasureIterator(Iterator):
    def __init__(self, treasures):
        self.treasures = treasures
        self.position = 0
    def has_next(self):
        return self.position < len(self.treasures)
    def next(self):
        if not self.has_next():
            raise StopIteration("Больше сокровищ нет")
        treasure = self.treasures[self.position]
        self.position += 1
        return treasure
 

class TreasureCollection:
    def __init__(self):
        self.treasures = []
    def add(self, treasure):
        self.treasures.append(treasure)
    def create_iterator(self):
         return TreasureIterator(self.treasures)


