print("\n\n--------------------Hospital---------------------\n\n\n")

print("welcome to hospital")

print("Patient condition\n\n1. critical\n2. high priority\n3. normal\n4. general\n")

x = input("enter correct category to continue: ")

match x:
    case "critical":
        print("immediately call the doctor")
    case "high priority":
        print("set this patient to high priority")
    case "normal":
        print("get doctor general concern")
    case "general":
        print("meet the doctor")
    case _:
        print("entered option is invalid")
        
