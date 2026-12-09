x = int(input("enter the bill amount: "))

a = (x*5)//100
b = (x*10)//100
c = (x*20)//100

print("the final bill amount: ", end = "")
print(("",(x))[x<2000], end = "")
print(("",(x-a))[2000<x<5000], end = "")
print(("",(x-b))[5000<x<10000], end = "")
print(("",(x-c))[x>10000], end = "")

"""dkjfsjhsldfhlskdfhlsk"""

