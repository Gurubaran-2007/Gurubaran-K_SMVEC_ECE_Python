a = input("enter the number:")
b = int(len(a))
c = []
for i in range(0, b, 1):
    d = int(a[i])
    c.append(d)

max_digit = max(c)
min_digit = min(c)
print("Max digit = ",max_digit)
print("Min digit = ",min_digit)
