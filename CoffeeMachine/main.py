from encodings import mac_latin2

MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "milk": 100,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte":  {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino":  {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 25,
        },
        "cost": 3.5,
    },
}
profit = 0
resources ={
    "water": 300,
    "milk": 200,
    "coffee": 100,
}
COIN_VALUES = {
        "quarters": 0.25,
        "dimes": 0.10,
        "nickles": 0.05,
        "pennies": 0.01
    }

def is_resource_sufficient(order_ingredients):
    is_resource_enough = True
    for ingredient in order_ingredients:
        if order_ingredients[ingredient] >= resources[ingredient]:
            print(f"Sorry there is not enough {ingredient}")
            is_resource_enough = False
    return is_resource_enough

def process_coins():
    print(" Please insert coins.")
    total = int(input("How many Quarters?:")) * 0.25
    total += int(input("How many dimes?:")) * 0.10
    total += int(input("How many Nickles?:")) * 0.05
    total += int(input("How many pennies?:")) * 0.01
    return total

def is_transaction_successful(money_received, drink_cost):
    if money_received >= drink_cost:
        change = round(money_received - drink_cost, 2)
        print(f" Here is the : ${change}")
        global profit
        profit += drink_cost
        return True
    else:
        print("Sorry there is not enough money, its refunded")
        return False

def make_coffee(drink_name, order_ingredients):
    """ Make coffee and consume the resources """
    for item in order_ingredients:
        if order_ingredients[item] >= resources[item]:
            print(f"Sorry there is not enough {item}")
        else:
            resources[item] -= order_ingredients[item]
    print(f" Enjoy your {drink_name} ")

is_on = True

while is_on:
    choice = input("What would you like? (espresso/latte/cappuccino):")
    if choice == "off":
        is_on = False
    elif choice == "report":
        print(f"water: {resources['water']}ml")
        print(f"milk: {resources['milk']}ml")
        print(f"coffee: {resources['coffee']}ml")
        print(f"Money: {profit}")
    else:
        drink = MENU[choice]
        print(f"drink: {drink}")
        if is_resource_sufficient(drink["ingredients"]):
           payment = process_coins()
           print(f" Payment: {payment}")
           if is_transaction_successful(payment, drink["cost"]):
               make_coffee(choice, drink["ingredients"])
