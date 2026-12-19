
# Unit 2 - Question 2.3
# Fault-Tolerant Scientific Calculator

import math

history = []

class NegativeSqrtError(Exception):
    pass

while True:
    print("\n--- SCIENTIFIC CALCULATOR ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Cosine")
    print("10. Show History")
    print("0. Exit")

    try:
        choice = int(input("Enter choice: "))

        if choice == 0:
            print("Calculator closed")
            break

        if choice == 10:
            print("Calculation History:", history)
            continue

        if choice < 1 or choice > 9:
            raise ValueError("Invalid choice")

        a = float(input("Enter first number: "))

        if choice in [1, 2, 3, 4, 5]:
            b = float(input("Enter second number: "))

        if choice == 1:
            result = a + b
            operation = "Addition"

        elif choice == 2:
            result = a - b
            operation = "Subtraction"

        elif choice == 3:
            result = a * b
            operation = "Multiplication"

        elif choice == 4:
            result = a / b
            operation = "Division"

        elif choice == 5:
            result = a ** b
            operation = "Power"

        elif choice == 6:
            if a < 0:
                raise NegativeSqrtError("Negative square root not allowed")
            result = math.sqrt(a)
            operation = "Square Root"

        elif choice == 7:
            result = math.log(a)
            operation = "Logarithm"

        elif choice == 8:
            result = math.sin(math.radians(a))
            operation = "Sine"

        elif choice == 9:
            result = math.cos(math.radians(a))
            operation = "Cosine"

    except ZeroDivisionError:
        print("Error: Cannot divide by zero")

    except NegativeSqrtError as e:
        print("Error:", e)

    except ValueError as e:
        print("Value Error:", e)

    except OverflowError:
        print("Error: Number too large")

    except Exception as e:
        print("Error:", e)

    else:
        print(operation, "Result:", result)
        history.append((operation, result))

    finally:
        print("Calculation attempt completed")
