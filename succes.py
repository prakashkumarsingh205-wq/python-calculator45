x = int(input("Enter a number: "))

y = int(input("Enter another number: "))


def operations():
    return input("Enter an operation (*, +, -, /): ")


def calculate(x, y, operation):
    if operation == "*":
        return x * y
    elif operation == "+":
        return x + y
    elif operation == "-":
        return x - y
    elif operation == "/":
        return x / y if y != 0 else print("Not defined")
    else:
        return "Invalid credentials"


operation = operations()
print("Result:", calculate(x, y, operation))
