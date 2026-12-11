import Account

account_balance = 0
print(" Welcome to Account Creation \n")

account_type = input(" Please enter your account type \n1.Deposits\n2.Savings\n")
initial_account_balance = float(input("Please enter your initial account balance \n"))
account_balance += initial_account_balance
do_further_transaction = True
while do_further_transaction:
    transaction_type = input(" Enter your transaction type \n1 for Deposits\n2 for Withdrawn\n0 for End transaction\n")
    if account_type == "Deposits":
        if transaction_type == "1":
            deposit_amount = float(input("Please enter your deposit amount \n"))
            account_balance = Account.define_deposits_account(deposit_amount, "deposits", account_balance)
            print(f"Your account Balance is: {account_balance}")
        elif transaction_type == "2":
            print(" Only Deposits transaction allowed for this account type,\nNo other transaction is allowed for this account type")
        elif transaction_type == "0":
            do_further_transaction = False
    elif account_type == "Savings":
        if transaction_type == "1":
            deposit_amount = float(input("Please enter your deposit amount \n"))
            account_balance = Account.define_savings_account(deposit_amount, "deposits", account_balance)
            print(f"Your account Balance is: {account_balance}")
        elif transaction_type == "2":
            withdraw_amount = float(input("Please enter your withdrawal amount \n"))
            account_balance = Account.define_savings_account(withdraw_amount, "withdrawals", account_balance)
            print(f"Your account Balance is: {account_balance}")
        elif transaction_type == "0":
            do_further_transaction = False