# Name: Pratik Karmakar
# Roll Number: RU-25-11000
# Unit: 2 | Question: 2.3
# Fault-Tolerant Scientific Calculator & Logger

import math

class NegativeSqrtError(Exception):
    """Raised when a real square root of a negative number is requested."""

history = []

def calculate(operation, a, b=None):
    if operation == "add":
        return a + b
    if operation == "subtract":
        return a - b
    if operation == "multiply":
        return a * b
    if operation == "divide":
        return a / b
    if operation == "power":
        return a ** b
    if operation == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot calculate real square root of a negative number.")
        return math.sqrt(a)
    if operation == "log":
        return math.log(a)
    if operation == "sin":
        return math.sin(math.radians(a))
    if operation == "cos":
        return math.cos(math.radians(a))
    if operation == "tan":
        return math.tan(math.radians(a))
    raise ValueError("Unknown operation.")

def main():
    operations = {
        "1": ("add", True), "2": ("subtract", True), "3": ("multiply", True),
        "4": ("divide", True), "5": ("power", True), "6": ("sqrt", False),
        "7": ("log", False), "8": ("sin", False), "9": ("cos", False),
        "10": ("tan", False)
    }
    while True:
        print("\nSCIENTIFIC CALCULATOR")
        print("1 Add  2 Subtract  3 Multiply  4 Divide  5 Power")
        print("6 Square root  7 Natural log  8 Sin  9 Cos  10 Tan")
        print("11 Show history  0 Exit")
        choice = input("Choose: ").strip()
        if choice == "0":
            break
        if choice == "11":
            print("Valid calculation history:")
            for item in history:
                print(item)
            continue
        if choice not in operations:
            print("Invalid menu choice.")
            continue
        operation, needs_two = operations[choice]
        try:
            a = float(input("Enter first value: "))
            b = float(input("Enter second value: ")) if needs_two else None
            result = calculate(operation, a, b)
        except ValueError as error:
            print("Value error:", error)
        except ZeroDivisionError:
            print("Error: division by zero is not allowed.")
        except OverflowError:
            print("Error: result is too large.")
        except NegativeSqrtError as error:
            print("Custom error:", error)
        else:
            record = f"{operation}({a}" + (f", {b}" if needs_two else "") + f") = {result}"
            history.append(record)
            print("Result:", result)
        finally:
            print("Audit: calculation attempt completed.")

if __name__ == "__main__":
    main()
