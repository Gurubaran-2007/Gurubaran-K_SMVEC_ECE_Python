print("-----------Welcom to Pakoda Bank-------------")

balance = 100000

a = int(input("enter the deposit amount: "))
balance += a
print("after deposit: ", balance)

b = int(input("enter the withdraw amount: "))
balance -= b
print("after withdraw: ", balance)

print("To know balance after Fixed Deposit")
c = int(input("enter the number of years, to know the balance amount = "))
balance *= c
print("after",c,"years of FD, the balance :", balance)

print("-----------EMI calculation---------")
print("to know amount to be paid based of the number of installment")
d = int(input("Enter the number of installments = "))
balance //= d
print("the amount to be paid based of chosen installment: ", balance)
