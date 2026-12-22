# Name: Aditya Kumar
# ERP: RU-25-10096
# Unit: 2
# Question Number: 2.2

operations = 0

def track_operation():
    global operations
    operations += 1

def fibonacci(n):
    track_operation()
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    track_operation()
    return 1 if n <= 1 else n * factorial(n - 1)

def recursive_sum(values):
    track_operation()
    return 0 if not values else values[0] + recursive_sum(values[1:])

def binary_search(values, target):
    track_operation()
    if not values:
        return -1
    middle = len(values) // 2
    if values[middle] == target:
        return middle
    if target < values[middle]:
        return binary_search(values[:middle], target)
    result = binary_search(values[middle + 1:], target)
    return -1 if result == -1 else middle + 1 + result

def greet(name="Student", message="Welcome"):
    return f"{message}, {name}!"

def show_scope():
    local_note = "This variable exists only inside show_scope()."
    print(local_note, "| global operation count:", operations)

def transform(numbers):
    non_negative = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, non_negative))
    discounted = list(map(lambda x: round(x * 0.90, 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    return non_negative, evens, discounted, squared

while True:
    print("\n1.Fibonacci 2.Factorial 3.Recursive sum 4.Binary search")
    print("5.Default/keyword arguments & scope 6.Data pipeline 0.Exit")
    choice = input("Choose: ").strip()
    try:
        if choice == "0":
            break
        elif choice == "1":
            n = int(input("Number of terms (0-30): "))
            if not 0 <= n <= 30: raise ValueError("Enter 0 to 30.")
            print([fibonacci(i) for i in range(n)])
        elif choice == "2":
            n = int(input("Non-negative integer (0-100): "))
            if not 0 <= n <= 100: raise ValueError("Enter 0 to 100.")
            print("Factorial:", factorial(n))
        elif choice == "3":
            values = list(map(int, input("Enter integers separated by spaces: ").split()))
            print("Recursive sum:", recursive_sum(values))
        elif choice == "4":
            values = sorted(map(int, input("Enter integers separated by spaces: ").split()))
            target = int(input("Target: "))
            print("Sorted list:", values, "| Index:", binary_search(values, target))
        elif choice == "5":
            print(greet(), "|", greet(message="Hello", name="Anirudh"))
            show_scope()
        elif choice == "6":
            values = list(map(float, input("Enter numbers separated by spaces: ").split()))
            clean, evens, discounted, squared = transform(values)
            print("Non-negative:", clean, "\nEvens:", evens)
            print("10% discounted:", discounted, "\nSquared:", squared)
        else:
            print("Invalid menu choice.")
            continue
    except (ValueError, RecursionError) as error:
        print("Input/operation error:", error)
    print("Tracked recursive/function operations:", operations)
