n = input("enter the word: ")

m = n.lower()

a = len(m)

count = 0
char =" "

for i in range(a):
    for j in range(a):
        if m[i] == m[j]:
            count += 1  
        else:
            count = 0
    if count == 1:
        char = m[i]
        count = 0
        break
    
        
if char:
    print("the non repeating first char in a word: ", char)
else:
    print("there is no non repeating char in the string")
            
#check this code
    
