class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance = self.__balance + amount

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance = self.__balance - amount
        else:
            print("Not enough balance")

    def show_balance(self):
        print("Balance:", self.__balance)


balance = int(input("Enter starting balance: "))
acc = BankAccount(balance)

amount = int(input("Enter amount to deposit: "))
acc.deposit(amount)
acc.show_balance()

amount = int(input("Enter amount to withdraw: "))
acc.withdraw(amount)
acc.show_balance()