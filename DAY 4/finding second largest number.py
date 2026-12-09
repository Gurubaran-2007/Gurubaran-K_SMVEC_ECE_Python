x = int(input("enter number of input you want to enter: "))
a = []
print("enter elements: ")
for i in range(0, x, 1):
    b = int(input())
    a.append(b)
larg = 1

for i in range(0, x,1):
    if a[i]>larg:
        larg = a[i]
a.remove(larg)

seclarg = 1

for j in range(0, x-1,1):
    if a[j]>seclarg:
        seclarg = a[j]

print("the second largest number: ", seclarg)

"""--------------------------------------------------------------------------"""
"""
n = int(input())
largest = int(input())
second = None

for i in range(n-1):
    num = int(input())

    if num>largest:
        second = largest
        largest = sum
    elif num<largest:
        if second is None or num>second:
            second = num
if second is None:
    print("No second largest distinct number")
else:
    print(second)
"""
