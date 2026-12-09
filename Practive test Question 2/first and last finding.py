a = input("enter the word: ")
b = input("enter the char to find its occurance: ")

if a.find(b) and a.rfind(b)==-1:
    print("char not found")
else:
    print(a.find(b))
    print(a.rfind(b))



