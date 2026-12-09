n = input("enter th string: ")
large = 0
a = " "
for i in n:
    b = n.count(i)
    if b>large:
        large = b
        a = i

print(a,"repeat most")
