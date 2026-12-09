x = int(input("enter the number to find its all factor in decending order: "))
a = []
for i in range(1,x+1,1):
    if x%i == 0:
        a.append(i)
leng = len(a)

print("factors in decending order: ")
for j in range(leng-1, -1, -1):
    print(a[j])
        
