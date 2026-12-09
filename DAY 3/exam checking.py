print("--------------Documents verification for Examination--------------")

x = input("Do you have Hall ticket (yes/no): ")
y = input("Do you have minimum eligible mark(yes/no): ")

if x == "yes":
    if y == "yes":
        print("permited to write exam")
else:
    print("not permited")
