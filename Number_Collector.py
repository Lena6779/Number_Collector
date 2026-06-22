print("Welcome to the Number Collector!")

print("=" * 40)

try:
    Number_1 = int(input("What is the first number? "))
except ValueError:
    print("That is not a valid number. Defaulting to 0.")
    Number_1 = 0

try:
      Number_2 = int(input("What is the second number? "))
except ValueError:
    print("That is not a valid number. Defaulting to 0.")
    Number_2 = 0

try:
    Number_3 = int(input("What is the third number? "))
except ValueError:
    print("That is not a valid number. Defaulting to 0.")
    Number_3 = 0


print("=" * 40)


print(f"You entered the numbers: {Number_1}, {Number_2}, and {Number_3}."
      f"\nThe sum of these numbers is: {Number_1 + Number_2 + Number_3}."
      f"\nThe average of these numbers is: {(Number_1 + Number_2 + Number_3) / 3:.2f}.")


print("=" * 40)


print("Thank you for using the Number Collector! Goodbye!")






                     