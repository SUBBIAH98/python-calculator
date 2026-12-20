from calculator import add, subtract, multiply, divide

while True:
    print("\n============")
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    choice = input("Choose operation: ").strip()

    if choice == '5':
        print("Exiting calculator. Goodbye!")
        break
    if choice in ['1', '2', '3', '4']:
        num1 = float(input("Enter first number:"))
        num2 = float(input("Enter second number:"))
        try:
            if choice == '1':
                print(f"{num1} + {num2} = {add(num1, num2)}")
            elif choice == '2':
                print(f"{num1} - {num2} = {subtract(num1, num2)}")
            elif choice == '3':
                print(f"{num1} * {num2} = {multiply(num1, num2)}")
            elif choice == '4':
                print(f"{num1} / {num2} = {divide(num1, num2)}")
        except ZeroDivisionError as e:
            print(f"Error: {e}")

        again = input("Do you want to perform another operation? (Y/N): ").strip().lower()
        if again != 'y':
            print("Thank you for using the calculator. Goodbye!")
            break