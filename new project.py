user_name = ["Prakash", "Jhonson", "Shivansh", "Rohit", "Suresh"]

user_password = ["Prakash45"]

x = input("Enter user_name: ")
if x in user_name:
    print("Hello, " + x + "!")
attempts = 2
while attempts > 0:
    y = input("Enter your user_password: ")
    if y in user_password:
        print("Welcome, " + x + "! You have successfully logged in.")
        break
    elif y not in user_password:

        attempts -= 1
        print("Invalid password. Please try again. Attempts left: " + str(attempts))
else:
    print("You have exceeded the maximum number of attempts. Please try again later.")

    print("Start listing")

a = int(input("Enter a number: "))

b = int(input("Enter another number: "))


def operations():
    return input("Enter an operation (*, +, -, /): ")


def calculate(a, b, operation):
    if operation == "*":
        return a * b
    elif operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "/":
        return a / b if b != 0 else print("Not defined")
    else:
        return "Invalid credentials"


operation = operations()
print("Result:", calculate(a, b, operation))

print("countinue listing")

z = input("Enter the amount: ")
print("Amount transferd")

print("listing completed")
print("Thanks for listing")

x = input("Enter user_name: ")
if x in user_name:
    print("Hello, " + x + "!")
y = input("Enter your user_password: ")
if y in user_password:
    print("Thank you, " + x + "! You have successfully logged out.")

elif y not in user_password:
    attempts -= 1
    print("Invalid password. Please try again. Attempts left: " + str(attempts))
else:
    print("You have exceeded the maximum number of attempts. Please try again later.")
