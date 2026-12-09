a = []

x = int(input("enter how many number you want to append in the list: "))

print("\nenter the numbers to append in the list: ")

for i in range(0, x):
    b = int(input())
    a.append(b)

find = int(input("enter the number to find its position in the list: "))

for j in range(0, x):
    if a[j] == find:
        position = j
        print("the number", find, "occur in the position", position)
        break
    
        

   
