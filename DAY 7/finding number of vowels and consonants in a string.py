n = input("enter a word: ")
m = n.lower()
count = 0
a = len(m)

for i in n:
    if i in "aeiou":
        count += 1
print("number of vowels: ", count)
print("number of consonant: " ,(a-count))
        
