print("----------FINDING PRIME NUMBER-----------\n\n")
x = int(input("enter an number to find it is prime or not: "))

isprime = 0

for i in range(2, x,1):
    if x%i == 0:
        isprime = 1
        break
    else:
        isprime = 0
if isprime == 0:
    print("it is prime number")
else:
    print("it is not a prime number")
