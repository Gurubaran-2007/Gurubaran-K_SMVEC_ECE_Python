a = input("enter the number = ")
length = len(a)
b = int(a)
for i in range(0, length, 1):
    for j in range(1, length, 1):
        count = 1
        if int(a[i]) == int(a[j]):
            count = count+1
    print("the element", a[i], "occur", count, "times")
