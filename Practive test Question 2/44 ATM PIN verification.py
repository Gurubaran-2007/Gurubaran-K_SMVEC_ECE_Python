pin = 1234
x = int(input("Enter the ATM PIN: "))
y = str(x)
leng = len(y)


if leng == 4:
    if x == pin:
        print("Access Granted")
    else:
        print("Incorrect PIN")
else:
    print("Invalid PIN Format")
