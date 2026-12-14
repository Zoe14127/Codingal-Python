import random
import math

lucky_number = random.randint(1, 10)
print("Lucky number:", lucky_number)

fun_choices = ["Play a game", "Solve a puzzle", "Read a story", "Draw something"]
random_activity = random.choice(fun_choices)
print("Random activity:", random_activity)

print("Guess the number from 1 to 5.")
secret_number = random.randint(1, 5)

while True:
    guess = int(input("Enter your guess: "))

    if guess == secret_number:
        print("Correct!")
        break
    else:
        print("Wrong guess. Try again.")

decimal_number = float(input("Enter a decimal number: "))
print("Ceiling value:", math.ceil(decimal_number))
print("Floor value:", math.floor(decimal_number))

x = 10
y = -5
print("Copy sign:", math.copysign(x, y))

negative_number = int(input("Enter a negative number: "))
print("Absolute value:", math.fabs(negative_number))

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print("GCD is:", math.gcd(num1, num2))