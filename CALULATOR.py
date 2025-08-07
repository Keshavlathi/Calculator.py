def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Cannot divide by zero!"
    return x / y

while True:
    print("\n" + "="*30)
    print("  SIMPLE CALCULATOR")
    print("="*30)
    print("1️⃣  Add (+)")
    print("2️⃣  Subtract (-)")
    print("3️⃣  Multiply (*)")
    print("4️⃣  Divide (/)")
    print("5️⃣  Exit")
    choice = input("\nChoose an operation (1-5): ")

    if choice == "5":
        print("\n👋 Exiting calculator. Goodbye!")
        break

    if choice not in ("1", "2", "3", "4"):
        print("\n Invalid choice. Try again.")
        continue

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("\n❌ Invalid input. Please enter numbers only.")
        continue

    if choice == "1":
        result = add(num1, num2)
        print(f"\n Result: {num1} + {num2} = {result}")

    elif choice == "2":
        result = subtract(num1, num2)
        print(f"\n Result: {num1} - {num2} = {result}")

    elif choice == "3":
        result = multiply(num1, num2)
        print(f"\n Result: {num1} * {num2} = {result}")

    elif choice == "4":
        result = divide(num1, num2)
        print(f"\n Result: {num1} / {num2} = {result}")
