class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance
        self.interest_rate = 0.02

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount

    def get_balance(self):
        return self.balance

    def yearly_interest(self):
        return self.balance * self.interest_rate


class SavingsAccount(BankAccount):
    def __init__(self, balance=0):
        super().__init__(balance)
        self.interest_rate = 0.03


def main():
    a = BankAccount(1000)
    a.deposit(500)
    a.withdraw(300)
    print("BankAccount Balance:", a.get_balance())
    print("BankAccount Yearly Interest:", a.yearly_interest())

    s = SavingsAccount(2000)
    s.deposit(1000)
    s.withdraw(500)
    print("SavingsAccount Balance:", s.get_balance())
    print("SavingsAccount Yearly Interest:", s.yearly_interest())


main()
