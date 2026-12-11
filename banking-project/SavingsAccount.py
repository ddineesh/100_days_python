from Account_Define import Account_Define
class SavingsAccount(Account_Define):
    def __init__(self, initial_balance=0.0):
        super().__init__()
        self.account_balance = initial_balance

    def deposit(self, amount):
        self.account_balance += amount
        return self.account_balance

    def withdraw(self, amount):
        self.account_balance -= amount
        return self.account_balance


def main():
    print(" Welcome to Account Creation \n")
    balance = float(input("Please enter your initial account balance \n"))
    account = SavingsAccount(balance)

    while True:
        transaction_type = input(
            " Enter your transaction type \n"
            "1 for Deposits\n2 for Withdrawn\n0 for End transaction\n"
        )

        if transaction_type == "1":
            amount = float(input("Please enter your deposit amount \n"))
            print(f"Your account Balance is: {account.deposit(amount)}")
        elif transaction_type == "2":
            amount = float(input("Please enter your withdrawal amount \n"))
            print(f"Your account Balance is: {account.withdraw(amount)}")
        elif transaction_type == "0":
            break


if __name__ == "__main__":
    main()