class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount

    def withdraw(self , amount):
        if amount > self.balance:
            self.balance = self.balance - amount
        else:
            print("Недостатньо коштів")

    def get_balance(self):
        return self.balance

acc1 = BankAccount("Настя", 100)
acc2 = BankAccount("Саша", 2000)
acc3 = BankAccount("Макс", 700)

acc1.deposit(200)
acc1.withdraw(678)
print("Настя:", acc1.get_balance())

acc2.withdraw(600)
acc2.deposit(100)
print("Саша:", acc2.get_balance())

acc3.deposit(509)
acc3.withdraw(1800)
print("Макс:", acc3.get_balance())