n = input("enter the string: ")

alpha = 0
digit = 0
space = 0
spe = 0

for i in n:
    if 'a' <= i <= 'z' or 'A' <= i <= 'Z':
        alpha += 1
    elif i.isdigit():
        digit += 1
    elif i == " ":
        space += 1
    else:
        spe += 1
print("Alphabets: ", alpha)
print("Digits: ", digit)
print("special charater: ", spe)
print("space: ", space)
