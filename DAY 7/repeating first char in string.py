n = input("enter the string: ")

for i in n:
    b = n.count(i)
    if b>1:
        print(i, "is first repeating char in string")
        break
