n = int(input("enter number of students: "))
m = int(input("enter number of subjects: "))
total = 0
for i in range(1, n+1):
    print("student ", i)
    for j in range(1, m+1):
        mark = int(input())
        
        total += mark
    print("total mark: ", total)
    print("average: ", (total/m))
