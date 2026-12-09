user_name = "harry"
password = 12345

a = input("user name: ")
b = int(input("password: "))

if a == user_name and b == password:
    print("login successful")

else:
    print("login failed")
