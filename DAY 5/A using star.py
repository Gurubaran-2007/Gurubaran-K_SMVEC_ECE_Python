
n = int(input())
for i in range(n):
    for j in range(n):
        if (i == 0 and 0<j<n-1) or (0<i<n and j==0 or j==n-1 and i != 0) or (i == 2 and 0<j<n-1) :
            print("*",end =" ")
            
            
        else:
            print(" ", end = " ")
            
        
    print()
    
    
