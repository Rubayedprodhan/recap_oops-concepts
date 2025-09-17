class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"{amount} Deposit money New Balance : {self.__balance}")
        else:
            print("Give the right amount!")

 
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"{amount} Money withdrawn is new balance: {self.__balance}")
        else:
            print(" Low balance or incorrect amount")

    def get_balance(self):
        return self.__balance



acc = BankAccount("Rubayed", 1000) 

print(f"Account holder: {acc.account_holder}")
print(f"Beginning balance: {acc.get_balance()}")

acc.deposit(500)   
acc.withdraw(300)   

print(f"Final Balance:{acc.get_balance()}")


acc.__balance = 99999 
print(f"Actual balance after direct change: {acc.get_balance()}")
