x = input("enter an number to check it is Harshad Number or Not: ")

summ = 0

leng = len(x)

for i in range(0, leng):
    summ += int(x[i])

if int(x)%summ == 0:
    print("It is an Harshad Number")
else:
    print("It is not an Harshad Number")
