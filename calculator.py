# Basic calculator program

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        raise ValueError("Cannot divide by zero.")
    return x / y

def calculator():
    try:
        first = float(input("Enter the first number: "))
        second = float(input("Enter the second number: "))
        operation = input("Enter operation (+, -, *, /): ")

        if operation == "+":
            result = add(first, second)
        elif operation == "-":
            result = subtract(first, second)
        elif operation == "*":
            result = multiply(first, second)
        elif operation == "/":
            result = divide(first, second)
        else:
            print("Invalid operation.")
            return

        print("Result:", result)

    except ValueError as e:
        print("Error:", e)

if __name__ == "__main__":
    calculator()
