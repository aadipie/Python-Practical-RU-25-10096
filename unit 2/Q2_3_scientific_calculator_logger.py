# Name: Aditya Kumar
# ERP: RU-25-10096
# Unit: 2
# Question Number: 2.3

import math

class NegativeSqrtError(Exception):
    """Raised when a real square root of a negative number is requested."""

history = []

def calculate(operation, value, second=None):
    if operation == "add": return value + second
    if operation == "subtract": return value - second
    if operation == "multiply": return value * second
    if operation == "divide": return value / second
    if operation == "power": return value ** second
    if operation == "sqrt":
        if value < 0: raise NegativeSqrtError("Cannot take real square root of a negative number.")
        return math.sqrt(value)
    if operation == "log":
        if value <= 0: raise ValueError("Logarithm requires a positive number.")
        return math.log(value)
    if operation == "sin": return math.sin(math.radians(value))
    if operation == "cos": return math.cos(math.radians(value))
    if operation == "tan": return math.tan(math.radians(value))
    raise ValueError("Unknown operation.")

print("Scientific Calculator (angles in degrees)")
while True:
    op = input("\nOperation (add/subtract/multiply/divide/power/sqrt/log/sin/cos/tan/quit): ").lower().strip()
    if op == "quit":
        break
    try:
        a = float(input("First value: "))
        b = float(input("Second value: ")) if op in {"add","subtract","multiply","divide","power"} else None
        result = calculate(op, a, b)
    except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as error:
        print("Calculation failed:", error)
    else:
        if not math.isfinite(result):
            print("Calculation failed: result is not finite.")
        else:
            history.append({"operation": op, "input": [a] if b is None else [a, b], "result": result})
            print("Result:", result)
    finally:
        print("Audit status: calculation attempt recorded; valid history entries =", len(history))

print("\n--- VALID CALCULATION HISTORY ---")
for item in history:
    print(item)
