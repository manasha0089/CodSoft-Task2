# Simple Calculator (Loop Version)

def calculator():
    print("Simple Calculator")
    print("Available operations: +, -, *, /")

    while True:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            operation = input("Enter operation (+, -, *, /): ")

            if operation == '+':
                result = num1 + num2
            elif operation == '-':
                result = num1 - num2
            elif operation == '*':
                result = num1 * num2
            elif operation == '/':
                if num2 == 0:
                    print("Error: Division by zero is not allowed.")
                    continue
                result = num1 / num2
            else:
                print("Invalid operation.")
                continue

            print(f"Result: {num1} {operation} {num2} = {result}")

            choice = input("Do you want to perform another calculation? (yes/no): ").lower()
            if choice != 'yes':
                print("Calculator session ended.")
                break

        except ValueError:
            print("Invalid input. Please enter valid numbers.")

# Run the calculator
calculator()
