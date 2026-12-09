x = int(input("enter the maths mark: "))
y = int(input("enter the science mark: "))
avg = (x+y)//2

print("scholarship eligible: ", x >= 80 and y >= 80 and avg >=85)
