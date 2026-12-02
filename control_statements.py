height = int(input("How tall are you in cm?: \n"))
weight = int(input("How much do you weigh in kg?: \n"))

if height > 120:
    print("Your height is greater than 120cm, you are allowed to ride")
else:
    print("Your height is less than 120cm, you are allowed to ride")

if height > 120 and  weight < 70:
    print("Your height is greater than 120cm, you are under 70 kg, you are allowed to ride")

bmi = weight / (height ** 2)
print(f"Your bmi is {bmi}")