try:
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    result = num1/num2
except ZeroDivisionError:
    print("You cannot divide by zero.")
except ValueError:
    print("Please enter valid whole numbers.")
except:
    print("Wrong Input.")
else:
    print("No Exceptions.")
finally:
    print("The result is: ", result)