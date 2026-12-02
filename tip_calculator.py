print("Welcome to Tip Calculator")
billAmount = float(input("what is the total bill amount?: \n"))
tipPercentage = int(input("How much percentage tip you want to give 7, 12, 25?: \n"))
person_count = int(input("How many people to split the bill?: \n"))
tipAmount = round(tipPercentage / billAmount * 100,2)
print(f"Tip Amount: $ {tipAmount}")
total_bill_amount = billAmount + tipAmount
print(f"total_bill_amount: $ {total_bill_amount}")
bill_per_person = total_bill_amount / person_count
print(f"bill_per_person: $ {bill_per_person}")
