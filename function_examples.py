# Leap year Project function
# year = int(input("Enter a year: "))
# def is_leap(year):
#     if year % 4 == 0:
#         if year % 100 == 0:
#             if year % 400 == 0:
#                 return True
#             else:
#                 return False
#         else:
#             return True
#     else:
#         return False
# print(is_leap(year))

# Target is the number up to which we count
def fizz_buzz(target):
    for number in range(1, target + 1):
        if number % 3 == 0 and number % 5 == 0:
            print("FizzBuzz")
        elif number % 3 == 0:
            print("Fizz")
        elif number % 5 == 0:
            print("Buzz")
        else:
            print(number)
fizz_buzz(50)

# def my_function():
#     print("Hello")
#     print("Bye")
# my_function()
#
# def add_two_numbers(a,b):
#     return a+b
#
# print(add_two_numbers(3,5))

# print("welcome to age calculator")
# your_current_age = 20
# def life_in_weeks(your_age):
#     total_weeks_till = 90 * 52
#     your_age_weeks = your_age * 52
#     total_weeks_left = total_weeks_till - your_age_weeks
#     return total_weeks_left
#
#
# print(f"You have {life_in_weeks(56)} weeks left.")

# your_current_age = 56
# def life_in_weeks(your_age):
#     years_remaining = 90 - your_age
#     weeks_remaining = years_remaining * 52
#     print(f"You have {weeks_remaining} weeks left.")

# first_name = input("Enter your first name: ")
# second_name = input("Enter your second name: ")
# def calculate_love_score(first_name, second_name):
#     true_contents = ['t','r','u','e']
#     love_contents = ['l', 'o', 'v', 'e']
#     first_name_chars = [*first_name]
#     second_name_chars = [*second_name]
#     print(true_contents)
#     print(love_contents)
#     print(first_name_chars)
#     print(second_name_chars)
#     true_love_score = "".join(first_name_chars + second_name_chars).count("".join(true_contents))
#     love_love_score = "".join(first_name_chars + second_name_chars).join("".join(love_contents))
#     print(true_love_score)
#     print(love_love_score)
# calculate_love_score(first_name, second_name)

#The below program to calculate the love score between 2 names

# first_name = input("Enter your first name: ")
# second_name = input("Enter your second name: ")
#
# def calculate_love_score(name1, name2):
#     combined_names = name1 + name2
#     lower_names = combined_names.lower()
#
#     t = lower_names.count("t")
#     r = lower_names.count("r")
#     u = lower_names.count("u")
#     e = lower_names.count("e")
#     first_digit = t + r + u + e
#
#     l = lower_names.count("l")
#     o = lower_names.count("o")
#     v = lower_names.count("v")
#     e = lower_names.count("e")
#     second_digit = l + o + v + e
#
#     score = int(str(first_digit) + str(second_digit))
#     print(score)
#
#
# calculate_love_score(first_name, second_name)

# year = int(input("Enter a year: "))
# def is_leap_year(year):
#     return year % 4 == 0 and year % 100 != 0 or year % 400 == 0
# print(f"The year you entered: {year} is leap year:  {is_leap_year(year)}")
#
# number = int(input("Enter a number: "))
# def is_prime(num):
#         if num == 2:
#             return True
#         if num == 1:
#             return False
#
#         # Loop through all the numbers between 2 and the number
#         for i in range(2, num):
#             # Check if the number (num) can be divided by the potential prime number
#             if num % i == 0:
#                 return False
#         # this return is outside the for loop which will only run once the loop finishes and none of the numbers are divisible. Therefore it is prime.
#         return True
# print(f"The number you entered: {number} is prime:  {is_prime(number)}")
