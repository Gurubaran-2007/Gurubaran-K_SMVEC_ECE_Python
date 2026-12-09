n = int(input())

for i in range(n):
    for j in range(n):
        if (0<=i<=n and j == i) or (i == i and j == (n-1)-i):
            print("*", end = "")
        else:
            print(" ", end = "")
    print()
