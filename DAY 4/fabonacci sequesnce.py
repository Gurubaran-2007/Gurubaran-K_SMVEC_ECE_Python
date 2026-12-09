print("-------------------Fabonacci series-----------------------")
x = int(input("enter the number for series limit: "))
a = 0
b = 1
print(a," ", end="")
print(b," ", end = "")
for i in range(0, x, 1):
    c = a+b
    if c == (a+b):
        print(c," ", end = "")
    temp = c
    a = b
    b = temp
    
