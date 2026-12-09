print("--------------------INSTAGRAM(Prototype)---------------------\n\n\n")

print("welcome to instagram")

print("1. Home\n2. Message\n3. Search\n4. Reels\n")

x = input("enter which tab are you willing to go: ")

match x:
    case "home":
        print("navigated to home")
    case "message":
        print("navigated to message")
    case "search":
        print("navigated to search")
    case "reels":
        print("navigated to reel")
    case _:
        print("choosed option is invalid")
      

