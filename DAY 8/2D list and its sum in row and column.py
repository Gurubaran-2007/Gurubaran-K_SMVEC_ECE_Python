
o = int(input("enter number of elements in sub list: "))

a = [[],[]]

print("enter the elements: ")
for i in range(2):
    for j in range(o):
        b = int(input())
        a[i].append(b)

print(a)

print("printing an element form the list: ", a[0][1],"\n\n")

#using sum() for row
print("row wise sum: ")

for k in a:
    print("total: ", sum(k))

#column wise sum using forloop
#check this
sum = 0 

for l in range(2):
    for n in range(o):
        for h in range(2):
            sum = a[l][n]
        
print(sum)
