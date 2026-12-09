n = int(input("enter end limit of sequence of the natural number: "))

for i in range(1, n+1):
    if i%5 == 0:
        continue
    else:
        print(i)
