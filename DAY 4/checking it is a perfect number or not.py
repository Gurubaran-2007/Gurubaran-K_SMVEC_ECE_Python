x = int(input("enter an number to check it is perfect number or not: "))

fac = 0

for i in range(1, x, 1):
    if x%i==0:
        fac += i
if fac == x:
    print("it is the perfect number")
else:
    print("it is not a perfect number")
