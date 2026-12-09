x = int(input("enter 'n' to fing Nth prime number: "))
pri = 0
for i in range(0, x):
    for j in range(1,100,1):
        for k in range(2, j, 1):
            if j%k != 0:
                prime = j
                pri = prime
    print(pri)

"""check this code"""
           

