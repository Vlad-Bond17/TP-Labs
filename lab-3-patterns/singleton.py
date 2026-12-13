class GameConfig:
    _instance = None
 
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
 
    def __init__(self):
        if not hasattr(self, "difficulty"):
            self.difficulty = "Средняя"
            self.max_players = 4
 
    @classmethod
    def get_instance(cls):
        return cls()
 
    def show(self):
        print(f"Сложность: {self.difficulty}")
        print(f"Максимум игроков: {self.max_players}")

