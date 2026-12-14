valid = False
while not valid:
   
    try:
        bill = float(input("Enter the bill amount: "))
        discount_percent = float(input("Enter the discount percent: "))
        num_people = int(input("Enter the number of people: "))

        discount_amount = bill * (discount_percent / 100)
        final_bill = bill - discount_amount
        amount_per_person = final_bill / num_people
    except ValueError:
        print("Invalid input.")
    except ZeroDivisionError:
        print("Number of people cannot be 0.")
    else:
        print("Final Bill: $", final_bill)
        print("Amount per person: $", amount_per_person)
        valid = True
    finally:
        print("Attempt finished.")
