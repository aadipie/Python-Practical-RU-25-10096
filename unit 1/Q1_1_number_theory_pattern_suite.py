# Name: Aditya Kumar
# ERP: RU-25-10096
# Unit: 1
# Question Number: 1.1

import math

def prime_check(n):
    if n < 2:
        return False
    for divisor in range(2, math.isqrt(n) + 1):
        if n % divisor == 0:
            return False
    return True

def prime_factors(n):
    factors, divisor = [], 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors

def is_armstrong(n):
    digits = str(abs(n))
    return sum(int(digit) ** len(digits) for digit in digits) == n

def is_palindrome(n):
    return str(n) == str(n)[::-1]

def pyramid(rows):
    for row in range(1, rows + 1):
        print(" " * (rows - row) + " ".join(str(x) for x in range(1, row + 1)))

def read_int(prompt, minimum=None):
    while True:
        try:
            value = int(input(prompt))
            if minimum is not None and value < minimum:
                raise ValueError(f"Enter a number >= {minimum}.")
            return value
        except ValueError as error:
            print("Invalid input:", error)

while True:
    print("\\n1.Prime factors/check  2.Armstrong/palindrome")
    print("3.GCD/LCM  4.Number pyramid  5.Future option  0.Exit")
    choice = input("Choose: ").strip()
    if not choice.isdigit():
        print("Enter a valid menu number.")
        continue
    choice = int(choice)
    if choice == 0:
        print("Goodbye!")
        break
    elif choice == 1:
        n = read_int("Enter a positive integer: ", 1)
        print("Prime:", prime_check(n))
        print("Prime factors:", prime_factors(n))
    elif choice == 2:
        n = read_int("Enter an integer: ")
        print("Armstrong:", is_armstrong(n))
        print("Palindrome:", is_palindrome(n))
    elif choice == 3:
        a, b = read_int("First integer: "), read_int("Second integer: ")
        gcd = math.gcd(a, b)
        lcm = abs(a * b) // gcd if gcd else 0
        print("GCD:", gcd, "LCM:", lcm)
    elif choice == 4:
        pyramid(read_int("Number of rows (1-20): ", 1))
    elif choice == 5:
        pass  # Reserved for a future feature.
        print("This option is reserved.")
    else:
        print("Unknown choice; try again.")
