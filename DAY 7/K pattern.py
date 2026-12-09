n = int(input())

for i in range(1,n+1):
    for j in range(n):
        if ((0<=i<n+1 and j == 0) or (0<=i<=(n+1)//2 and j == (n-1)-i) or
            ((n//2)+2<=i<n+2 and j == i-2)):
            print("*", end = "")
        else:
            print(" ", end = "")
    print()
