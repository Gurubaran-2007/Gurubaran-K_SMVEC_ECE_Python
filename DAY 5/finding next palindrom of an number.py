y = int(input("enter the number to find next palindrom of it: "))
x = y + 1
li = []
lii = li.reverse()


b = str(x)
leng = len(b)

for i in range(0, leng):
    li.append(int(b[i]))
for j in range(0, leng):
    if li[j] == lii[j]:
        print(b)
        break
    else:
        li.clear()
        x += 1


"""check this code"""
        
