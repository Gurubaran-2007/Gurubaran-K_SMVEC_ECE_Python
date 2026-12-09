print("-----------------Electricity Meter Warning-------------------\n\n")

x = int(input("Enter the current consumed in units: "))

if x<100:
    print("Low Consumption")
elif 100<=x<=300:
    print("Normal Consumption")
elif 300<x<=500:
    print("High Consumption")
else:
    print("Excessive Consumption")
