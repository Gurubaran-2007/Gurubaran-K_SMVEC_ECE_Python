n = input("enter the string: ")

b = n.split(" ")

large = 0
largest = " "

m = len(b)

for i in range(m):
    if len(b[i]) > large:
        large = len(b[i])
        largest = b[i]

print("the largest word in string: ", largest)
