x = int(input("enter the number to find factorial: "))
a = x
fac = 1

while 0<x<=a:
    fac *= x
    x -= 1
print(fac)

"""
x = int(input("enter the number to find factorial: "))

fac = 1
for i in range(1, x+1):
    fac *= i
print(fac)


* if range is know then use for loop
* if it is condition based then use while loop
