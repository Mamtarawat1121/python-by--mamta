class Bank:
    def __init__(self, bank_name):
        self.bank_name = bank_name

    def bank_details(self):
        print("Bank:", self.bank_name)



class Account(Bank):
    def __init__(self, bank_name, name, balance):
        super().__init__(bank_name)
        self.name = name
        self.__balance = balance


    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit successful")
        else:
            print("Invalid amount")

    def get_balance(self):
        return self.__balance


class SavingsAccount(Account):
    def __init__(self, bank_name, name, balance, interest):
        super().__init__(bank_name, name, balance)
        self.interest = interest

    def calculate_interest(self):
        return self.get_balance() * self.interest / 100


s = SavingsAccount("SBI", "Mamta", 10000, 5)




s.bank_details()
s.deposit(2000)

print("Balance:", s.get_balance())
print("Interest:", s.calculate_interest())