print("----------Shopping----------")

a = int(input("enter the price of the selected product = "))
b = int(input("enter the quantity of the selected product = "))

total_cost = a*b

print("by 15% discount : ")

final_price = total_cost - ((total_cost*10)/100)

print("the price to be paid = ", final_price)
