class BankAccount:

    def __init__(self,name):
        self.name = name
        self.__balance = 0
        self._transaction = []

    @property
    def balance(self):
        return self.__balance

    def deposit(self,amount):
        self.__balance += amount
        self._transaction.append(f"Deposited ${amount}")

    def withdraw(self,amount):
        assert amount < self.__balance , "can not withdraw"
        self.__balance -= amount
        self._transaction.append(f"Withdrew ${amount}")

    def check_balance(self):
        print(self.__balance)

    def show_history(self):
        print(self._transaction)


    









