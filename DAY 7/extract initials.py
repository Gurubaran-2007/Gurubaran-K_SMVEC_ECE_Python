n = input("enter the name: ")

b = n.split(" ")
c = []

leng = len(b)
for i in range(leng):
    now = b[i]
    c.append(now[0])
print("Initial: ", (".".join(c)).upper())
    
