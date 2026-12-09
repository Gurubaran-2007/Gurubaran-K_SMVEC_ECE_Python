a = int(input("enter how many tables to print: "))

b = int(input("enter how much multiples for each table to be printed: "))

for i in range(1,a+1):
    print("Table: ",i)
    for j in range(1, b+1):
        print(i, "x", j, "=", i*j)
    print()
        
