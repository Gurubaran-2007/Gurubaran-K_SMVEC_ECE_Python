fac = 0
for i in range(6, 1000, 1):
    for j in range(1, i, 1):
        if i%j==0:
            fac += j
    if fac == i:
        print(i)

    fac = 0
