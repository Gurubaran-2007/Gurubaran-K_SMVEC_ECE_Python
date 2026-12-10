#CRUD operation(create, read, update, delete)
a = []

n = int(input("enter number of elements(>5): "))
print("enter elements: ")
for i in range(n):
    b = int(input())
    a.append(b)
print("Created: ",a)

print("Readed: ", a)

a[3] = 5

print("Updated: ", a)

a.remove(a[2])

print("Deleted: ", a)
