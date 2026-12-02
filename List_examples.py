fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

#aggregation functions

student_scores = [123,434,335,234,345,351,645,674,642]
total_marks = 0
for score in student_scores:
    total_marks += score
print(student_scores)
print(total_marks)

#fizzbuzz game

number_range = range(1,101)
for number in number_range:
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")
    elif number % 3 == 0:
        print("Fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)