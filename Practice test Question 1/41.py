balance = 10000
x = int(input("enter the withdraw amount: "))

print("withdrawal is possible: ", x<balance and x%500 == 0)
