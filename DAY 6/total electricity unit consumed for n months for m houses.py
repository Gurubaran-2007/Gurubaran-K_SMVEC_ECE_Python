n = int(input("enter number of houses: "))

m = int(input("enter the months to calculate: "))
total = 0
for i in range(1, n+1):
    print("House: ",i,"\n")
    for j in range(1, m+1):
        print("month ",j)
        unit = int(input())
        total += unit
    print("total unit consumed: ", total,"\n\n")
        
    
