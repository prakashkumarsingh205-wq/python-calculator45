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
    else:
        attempts -= 1
        print("Invalid password. Please try again. Attempts left: " + str(attempts))
else:
    print("You have exceeded the maximum number of attempts. Please try again later.")
