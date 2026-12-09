x = input("enter the number: ")

y = int(input("enter an digit to find it times of occurence: "))
count = 0
leng = len(x)

for i in range(0, leng):
    if int(x[i]) == y:
        count += 1
print("\nThe digit",y,"occur",count,"times")
