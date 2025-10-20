class BankAccount:
    def __init__(self, initial_balance):
        self.__balance = initial_balance
    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited: {amount}")
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrawn: {amount}")
        else:
            print("Insufficient balance!")
    def get_balance(self):
        print(f"Current Balance: {self.__balance}")
account1 = BankAccount(1000)
account1.deposit(500)
account1.withdraw(300)
account1.get_balance()