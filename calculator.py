# Simple Calculator in Python

def calculator():
    print("=== Python Calculator ===")
    print("Choose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")

    while True:
        choice = input("\nEnter your choice (1-5): ")

        if choice == "5":
            print("Goodbye!")
            break

        if choice not in ("1", "2", "3", "4"):
            print("Invalid choice. Please choose from 1 to 5.")
            continue

        try:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
        except ValueError:
            print("Please enter valid numbers.")
            continue

        if choice == "1":
            result = num1 + num2
            symbol = "+"
        elif choice == "2":
            result = num1 - num2
            symbol = "-"
        elif choice == "3":
            result = num1 * num2
            symbol = "*"
        else:
            if num2 == 0:
                print("Error: Cannot divide by zero.")
                continue
            result = num1 / num2
            symbol = "/"

        print(f"Result: {num1:g} {symbol} {num2:g} = {result:g}")


if __name__ == "__main__":
    calculator()
