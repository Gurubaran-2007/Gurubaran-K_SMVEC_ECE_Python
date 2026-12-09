a = int(input("enter the consumed units: "))

es = a<=100 and a*2
x, re = (a>=100 and 100*2), a-100
y, ri = (re >= 100 and 100*3), re - 100
z = ri>=0 and ri*5

print("bill is: ",(es+x+y+z))
