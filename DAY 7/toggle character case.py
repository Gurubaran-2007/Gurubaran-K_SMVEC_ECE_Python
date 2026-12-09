n = input("enter the word: ")

ch = " "

for i in n:
    if i == i.upper():
        a = i.lower()
        ch += a
    else:
        b = i.upper()
        ch += b
print("the final word is: ", ch)


#sir program
"""

word = input()
result = " "

for ch in word:
    if 'a' <= ch <= 'z':
        result += chr(ord(ch) - 32)
    elif 'A' <= ch <= 'B':
        result += chr(ord(ch) + 32)
    else:
        result += ch
print(result)

"""
