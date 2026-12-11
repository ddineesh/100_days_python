class Account_Define:
    def __init__(self):
        self.deposits = 0.0
        self.withdraws = 0.0
    def deposit(self, deposit_amount):
        self.deposits += deposit_amount
        return self.deposits
    def withdraw(self, withdraw_amount):
        self.withdraws -= withdraw_amount
        return self.withdraws
    def end_transaction(self):
        self.deposits += self.withdraws
        return self.deposits
