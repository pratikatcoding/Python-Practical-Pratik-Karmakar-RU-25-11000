# Name: Pratik Karmakar
# Roll Number: RU-25-11000
# Unit: 2 | Question: 2.2
# Functional Data Pipeline & Recursive Toolkit

operation_count = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    return 1 if n <= 1 else n * factorial(n - 1)

def recursive_sum(values):
    return 0 if not values else values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)

def tracked_operation(value, multiplier=1):
    global operation_count
    operation_count += 1
    return value * multiplier

def describe_person(name, course="Python"):
    return f"{name} is learning {course}."

def transform_numbers(numbers):
    cleaned = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * 0.90, 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    return cleaned, evens, discounted, squared

def main():
    while True:
        print("\nFUNCTIONAL DATA PIPELINE")
        print("1. Fibonacci  2. Factorial  3. Recursive list sum")
        print("4. Recursive binary search  5. Map/filter pipeline")
        print("6. Function arguments and scope  0. Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                n = int(input("How many Fibonacci terms (0-30)? "))
                if not 0 <= n <= 30:
                    raise ValueError("Choose a value from 0 to 30.")
                print([fibonacci(i) for i in range(n)])
            elif choice == "2":
                print("Factorial:", factorial(int(input("Enter a non-negative integer: "))))
            elif choice == "3":
                values = list(map(int, input("Enter integers separated by spaces: ").split()))
                print("Recursive sum:", recursive_sum(values))
            elif choice == "4":
                values = sorted(map(int, input("Enter integers separated by spaces: ").split()))
                target = int(input("Value to search: "))
                print("Sorted list:", values)
                print("Index:", recursive_binary_search(values, target))
            elif choice == "5":
                values = list(map(float, input("Enter numbers separated by spaces: ").split()))
                cleaned, evens, discounted, squared = transform_numbers(values)
                print("Cleaned (non-negative):", cleaned)
                print("Even values:", evens)
                print("After 10% discount:", discounted)
                print("Squared even values:", squared)
            elif choice == "6":
                name = input("Name: ")
                course = input("Course (press Enter for default Python): ").strip()
                print(describe_person(name) if not course else describe_person(name, course=course))
                print("Tracked result:", tracked_operation(5, multiplier=3))
                print("Global operation count:", operation_count)
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Try again.")
        except (ValueError, RecursionError) as error:
            print("Input/operation error:", error)

if __name__ == "__main__":
    main()
