print("Item        Price")
print("Pizza       Rs 250\nBurger      Rs 120\nSandwich    Rs 100\nPasta       Rs 180")

x = input("Enter the food to order: ")
y = int(input("Enter the Quantity: "))
print("\n\n")
print("total bill amount for selected food: ", end="")
match x:
    case "pizza":
        print(y*250)
    case "burger":
        print(y*120)
    case "sandwich":
        print(y*100)
    case "pasta":
        print(y*180)
    case _:
        print("Selected food item is unavailable")
