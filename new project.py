user_name = ["Prakash", "Jhonson", "Shivansh", "Rohit", "Suresh"]
user_password = ["Prakash45"]

# LOGIN SECTION
x = input("Enter user_name: ")
if x not in user_name:
    print("Invalid username!")
else:
    print("Hello, " + x + "!")
    attempts = 2
    while attempts > 0:
        y = input("Enter your user_password: ")
        if y in user_password:
            print("Welcome, " + x + "! You have successfully logged in.")
            break
        else:
            attempts -= 1
            if attempts > 0:
                print("Invalid password. Please try again. Attempts left: " + str(attempts))
            else:
                print("You have exceeded the maximum number of attempts.")
                exit()  # Stop execution
    
    # CALCULATOR SECTION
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
            return a / b if b != 0 else "Error: Division by zero"
        else:
            return "Invalid operation"
    
    operation = operations()
    print("Result:", calculate(a, b, operation))
    
    print("Continue listing")
    
    z = input("Enter the amount: ")
    print("Amount transferred")
    
    print("Listing completed")
    print("Thanks for listing")
    
    # LOGOUT SECTION
    x = input("Enter user_name: ")
    if x in user_name:
        print("Hello, " + x + "!")
        y = input("Enter your user_password: ")
        if y in user_password:
            print("Thank you, " + x + "! You have successfully logged out.")
        else:
            print("Invalid password. Logout cancelled.")
    else:
        print("Invalid username. Logout cancelled.")
