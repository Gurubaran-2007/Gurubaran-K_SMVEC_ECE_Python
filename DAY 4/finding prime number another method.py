print("checking prime")

x = int(input("enter the number to check prime or not: "))

count = 0

for i in range(1, x+1, 1):
    if x%i==0:
        count += 1
if count == 2:
    print("it is a prime number")
else:
    print("it is not a prime number")
