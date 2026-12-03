import system

print("Create user attempt: ")
system.createUser(input("Enter Username: "), input("Enter Password: "))
print("Login user attempt: ")
print(system.loginUser(input("Enter Username: "),input("Enter Password: ")))