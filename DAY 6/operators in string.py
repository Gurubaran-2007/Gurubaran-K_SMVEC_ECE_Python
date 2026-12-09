word = "hi, i am gurubaran"

#title()
print(word.title(), "\n\n")

#strip()
print(word.strip(), "\n\n")

#split()
print(word.split(","), "\n\n")

#join()
aa = ["python", "java", "easy"]
print("*".join(aa), "\n\n") 

#replace()
a = "java is easy"
b = a.replace("java","Python")
print(b, "\n\n")


a1 = "programming"
#find()
print(a1.find("a"), "\n\n") #if found return its index else return -1

#index()
print(a1.index("a"), "\n\n") #if it has this element return the index else return error


#count()
a2 = "programming"

print(a2.count("m"))
print(a2.count("og"), "\n\n")

#Startswith() is will return true or false
email = "Student@123gmail.com"
print(email.startswith("Student"))
print(email.startswith("Staff"), "\n\n")

#isalpha()/ isdigit()/ isalnum()  return true or false
a3 = "python"
a33 = int(123)
a333 = "python123"
print(a3.isalpha())
print(a333.isalnum()) #alpha numeric
print(a33.isdigit()) #not working see it

