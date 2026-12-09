n = input("enter the string: ")
a = len(n)
b = n[a::-1]
c = b.split(" ")
num = len(c)
for i in range(num-1,-1,-1):
    print(c[i],end = " ")


