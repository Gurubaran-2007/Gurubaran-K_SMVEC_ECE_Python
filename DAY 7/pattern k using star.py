n = int(input())

for i in range(n):
    for j in range(n):
        if ((0<=i<=n and j == 0) or (0<=i<=(n)//2 and j == (n-1)-i) or
            ((n//2)<i<=n and j == i)):
            print("*", end = "")
        else:
            print(" ", end = "")
    print()
