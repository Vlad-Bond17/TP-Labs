from proxy import ChestProxy
from adapter import JackSparrowCompass, CompassAdapter, Navigator
from bridge import BlackPearl, FlyingDutchman, WindMovement, MagicMovement
 
def main():
    print("| STRUCTURAL PATTERNS |")
 
    print("\n PROXY ")
    chest=ChestProxy()
 
    print("Попытка открыть сундук неправильным ключом:")
    chest.open("WrongKey")
    print("\nПопытка открыть сундук правильным ключом:")
    chest.open("DavyJonesKey")
 
    print("\n ADAPTER ")
    jack_compass = JackSparrowCompass()
    compass = CompassAdapter(jack_compass)
    navigator = Navigator(compass)
    navigator.navigate()
 
    print("\n BRIDGE ")
    black_pearl = BlackPearl(WindMovement())
    flying_dutchman = FlyingDutchman(MagicMovement())
    black_pearl.sail()
    flying_dutchman.sail()
 
    print("\nСмена способа передвижения Чёрной Жемчужины:")
    black_pearl.set_movement(MagicMovement())
    black_pearl.sail()
 
if __name__ == "__main__":
     main()