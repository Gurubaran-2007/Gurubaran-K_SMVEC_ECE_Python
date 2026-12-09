
a = input("enter the number to check it is amstrong number or not = ")
con = int(a)
b = len(a)
l = []
for i in range(0, b, 1):
    c = int(a[i])
    d = c**b
    l.append(d)
s = sum(l)
if s==con:
    print("it is amstrong number")
else:
    print("it is not amstrong number")

    
    
