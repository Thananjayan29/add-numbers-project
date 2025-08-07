from inputs import get_numbers
from calculator import add_numbers

while True:
    try:
        num1, num2 = get_numbers()
        add_numbers(num1, num2)
    except ValueError:
        print("Please enter valid numbers.")
        continue

    again = input("Do you want to add more numbers? (yes/no): ").strip().lower()
    if again != 'yes':
        print("Exiting the program.")
        break
