mark = int(input("enter the mark = "))
pass_mark = int(input("enter the pass mark = "))

print("passed: ", mark >= pass_mark)
print("distinction: ", mark >= 75)
print("failed: ", mark < pass_mark)
print("exactly 75: ", mark == 75)
print("not 100: ", mark != 100)
