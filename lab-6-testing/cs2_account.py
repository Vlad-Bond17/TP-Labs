class CS2Account:
    def __init__(self, nickname, balance=0.0, logger=None):
        if balance< 0:
             raise ValueError("Баланс не может быть отрицательным")
        self.nickname = nickname
        self.balance = balance
        self.logger = logger
 
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть больше нуля")
        self.balance += amount
        if self.logger:
            self.logger.log(f"Пополнение кошелька: {amount}")
 
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Стоимость покупки должна быть больше нуля")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        if self.logger:
            self.logger.log(f"Покупка предмета: {amount}")
 
    def getBalance(self):
         return self.balance

