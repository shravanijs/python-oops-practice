from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class Cash(Payment):
    def pay(self, amount):
        print("Paid", amount, "by cash")


class UPI(Payment):
    def pay(self, amount):
        print("Paid", amount, "by UPI")


amount = int(input("Enter amount: "))
choice = input("Enter cash or upi: ")

if choice == "cash":
    p = Cash()
    p.pay(amount)
elif choice == "upi":
    p = UPI()
    p.pay(amount)
else:
    print("Invalid choice")