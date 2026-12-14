from abc import ABC, abstractmethod
 
class NavigatorCompass(ABC):
    @abstractmethod
    def get_destination(self):
        pass
 
class JackSparrowCompass:
    def show_wish(self):
        return "Сундук с сердцем Дейви Джонса"
 
class CompassAdapter(NavigatorCompass):
    def __init__(self, compass):
        self.compass = compass
    def get_destination(self):
        return self.compass.show_wish()
 
 
class Navigator:
    def __init__(self, compass):
        self.compass= compass
    def navigate(self):
        print(f"компАс указывает на: {self.compass.get_destination()}")
