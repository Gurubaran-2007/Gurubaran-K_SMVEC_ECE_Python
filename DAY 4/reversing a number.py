a = int(input("enter the number to reverse: "))
b = str(a)
leng = len(b)
for i in range(leng-1, -1, -1):
    f = print(int(b[i]), end = "")


"""
n = int(input())
reverse = 0

while n>0:
  digit = n%10
  reverse = reverse*10+digit
  n//=10
print(reverse)
"""
