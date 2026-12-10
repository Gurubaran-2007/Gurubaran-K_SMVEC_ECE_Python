# operations in list
a = [1,2,3]

# append()
a.append(10)
print(a,"\n\n")

#insert()
a.insert(-1,4)
a.insert(0,3)
print(a, "\n\n")

#extend()
i = [4,5,6]
a.extend(i)
print(a, "\n\n")

#remove() it delete first occurance
a.remove(3)
print(a, "\n\n")

#pop()
a.pop()
a.pop(2)
print(a, "\n\n")

#clear() to get empty list
b = [1,2,3,4,5]
b.clear()
print(b, "\n\n")

#sort() to sort in acending order
a.sort()
print(a, "\n\n")

#reverse() to reverse the list
a.reverse()
print(a, "\n\n")

#Index
h = a.index(5)
print(h, "\n\n")

#count() to count number of occurance of an element
i = a.count(4)
print(i, "\n\n")



