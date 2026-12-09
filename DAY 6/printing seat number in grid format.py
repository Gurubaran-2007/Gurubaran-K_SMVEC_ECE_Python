n = int(input("enter rows: "))
m = int(input("enter column: "))
seat = 1
for i in range(n):
    for j in range(m):
        print(seat, end=" ")
        seat += 1
    print()
