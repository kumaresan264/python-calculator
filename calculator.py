import math

def add(x, y): return x + y
def subtract(x, y): return x - y
def multiply(x, y): return x * y
def divide(x, y): return x / y if y != 0 else "Error: Cannot divide by zero"
def sqrt(x): return math.sqrt(x) if x >= 0 else "Error: Negative input"

while True:
    print("\n=== Python Calculator ===")
    print("1. Add\n2. Subtract\n3. Multiply\n4. Divide\n5. Square Root\n6. Exit")
    choice = input("Choose operation (1-6): ")

    try:
        if choice == '1':
            x = float(input("Enter first number: "))
            y = float(input("Enter second number: "))
            print("Result:", add(x, y))
        elif choice == '2':
            x = float(input("Enter first number: "))
            y = float(input("Enter second number: "))
            print("Result:", subtract(x, y))
        elif choice == '3':
            x = float(input("Enter first number: "))
            y = float(input("Enter second number: "))
            print("Result:", multiply(x, y))
        elif choice == '4':
            x = float(input("Enter first number: "))
            y = float(input("Enter second number: "))
            print("Result:", divide(x, y))
        elif choice == '5':
            x = float(input("Enter number: "))
            print("Result:", sqrt(x))
        elif choice == '6':
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")
    except ValueError:
        print("Error: Please enter valid numbers.")