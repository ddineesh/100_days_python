def define_savings_account(transaction_amount,transaction_type, account_balance):
    over_draft = False
    if transaction_type == "deposits":
        account_balance += transaction_amount
    elif transaction_type == "withdrawals":
        account_balance -= transaction_amount
    return account_balance


def define_deposits_account(transaction_amount, transaction_type, account_balance):
    print(" Deposit Account Creation")
    over_draft = False
    if transaction_type == "deposits":
        account_balance += transaction_amount
    else:
        print(" Only Deposits transaction allowed for this account type,\nNo other transaction is allowed for this account type")
    return account_balance

def define_withdrawal_account(transaction_amount, account_balance):
    account_balance -= transaction_amount
    print(" Amount withdrawn {}".format(account_balance))
    return account_balance

def define_deposit_account(transaction_amount, account_balance):
    account_balance += transaction_amount
    print(" Amount withdrawn {}".format(account_balance))
    return account_balance
