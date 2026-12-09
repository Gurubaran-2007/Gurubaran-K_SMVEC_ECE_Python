a = int(input("enter the number = "))
b = int(input("enter the number = "))
print("the LCM and HCF of the two number is:")

if a>b:
    high = int(b)
else:
    high = int(a)

LCM = int(1)

for i in range(1, high, 1):
    if a%i == 0 & b%i == 0:
        HCF = i
for i in range(1, high, 1):
    if a%i == 0 & b%i == 0:
        LCM = i
        break
print("LCM = ", LCM)
print("HCF = ", HCF)

