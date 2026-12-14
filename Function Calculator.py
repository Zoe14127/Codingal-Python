def add(a,b):
    return a + b
def subtract(a,b):
    return a - b
def multiply(a,b):
    return a * b
def divide(a,b):
    return a / b

print("FUNCTION CALCULATOR")

try:
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    operation = input("Enter the operation (add, subtract, multiply, divide): ").lower()

    if operation == "add":
        result = add(num1, num2)
        print("Result:", result)
    elif operation == "subtract":
        result = subtract(num1, num2)
        print("Result:", result)
    elif operation == "multiply":
        result = multiply(num1, num2)
        print("Result:", result)
    elif operation == "divide":
        result = divide(num1, num2)
        print("Result:", result)
    else:
        print("Unknown operation.")
except ValueError:
    print("Invalid input.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
finally:
    print("Thank you for using the calculator.")