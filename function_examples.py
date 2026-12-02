# def my_function():
#     print("Hello")
#     print("Bye")
# my_function()
#
# def add_two_numbers(a,b):
#     return a+b
#
# print(add_two_numbers(3,5))

print("welcome to age calculator")
your_current_age = 20
def life_in_weeks(your_age):
    total_weeks_till = 90 * 52
    your_age_weeks = your_age * 52
    total_weeks_left = total_weeks_till - your_age_weeks
    return total_weeks_left


print(f"You have {life_in_weeks(56)} weeks left.")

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

first_name = input("Enter your first name: ")
second_name = input("Enter your second name: ")

def calculate_love_score(name1, name2):
    combined_names = name1 + name2
    lower_names = combined_names.lower()

    t = lower_names.count("t")
    r = lower_names.count("r")
    u = lower_names.count("u")
    e = lower_names.count("e")
    first_digit = t + r + u + e

    l = lower_names.count("l")
    o = lower_names.count("o")
    v = lower_names.count("v")
    e = lower_names.count("e")
    second_digit = l + o + v + e

    score = int(str(first_digit) + str(second_digit))
    print(score)


calculate_love_score(first_name, second_name)
