
n = 5
for i in range(n):
    print(i, end="")
    print("")

print("---------")

n = 5
for i in range(n):
    for j in range(i+1):
        print(j+1, end="")
    print()   
print("---------")   
n = 5
for i in range(n,0,-1): # starts / stop / step
    for j in range(1,i+1):
        print(j, end="")
    print()   
print("---------")  
n = 5
for i in range(n):  # n refers to the number of rows
    for j in range(i): # i refers to the number of columns
        print(j+1, end="") # j refers to what to print
    print() 
print("---------")  
n = 5
for i in range(n):
    for j in range(i+1):
        print(j, end="")
    print()   

print("---------")

n = 5
for i in range(n):
    for j in range(i+1):
        print(i+1, end="")
    print()

print("---------")

n = 5
for i in range(n):
    for j in range(i+1):
        print(chr(65+j), end="")
    print()

print("---------")

n = 5
for i in range(n):
    for j in range(i+1):
        print(chr(65+i), end="")
    print()

print("---------")

n = 5
for i in range(n):
    print('*'*(i+1))

print("---------")

n = 5
for i in range(n,0,-1):
    print('*'* i)  

print("---------")
n = 5
for i in range(n):
    print(" " * i + "*" * (2*(n-i)-1))
print("---------")
n = 5
for i in range(n):
    print(' '* (n-i-1) +'*'* (2*i+1))   
print("---------") 
n = 5
for i in range(n):
    for j in range(n):
        if j == n//2 or i == n//2: # n//2 is the middle index for odd n 
            print("*", end="")
        else:
            print(" ", end="") # end="" is used to print on the same line
    print()   
print("---------") 
n = 5 
for i in range(n): # 0,1,2,3,4 rows
    for j in range(n): # 0,1,2,3,4 columns
        if j == 0 or i == 0 or j == n-1 or i == n-1: # j == 0 is the first column, i == 0 is the first row, j == n-1 is the last column, i == n-1 is the last row
            print("*", end="")
        else:
            print(" ", end="")
    print()   
print("---------") 


n = 5
for i in range(n):
    for j in range(n):
        if j == i or j == n-i-1: # j == i is the main diagonal, j == n-i-1 is the anti-diagonal
            print("*", end="") 
        else:
            print(" ", end="")
    print()

n = 5
for i in range(n):
    for j in range(n):
        print(f"({i},{j})", end="") # f-string is used to format the string with variables
    print()
