'''Write a Python program to read two matrices from the user and perform matrix addition and matrix 
multiplication. Write separate user-defined functions to read a matrix, display a matrix, add two 
matrices, and multiply two matrices. Display the two input matrices and the corresponding resultant 
matrices for both addition and multiplication. The program should check whether the given 
matrices are suitable for the required operation before performing it'''

r1=int(input("Row 1"))
r2=int(input("Row 2"))
c1=int(input("Column 1"))
c2=int(input("Column 2"))

m1 = []
for i in range(r1):
    row = []          
    for j in range(c1): 
        a = int(input())
        row.append(a) 
    m1.append(row)
    
m2 = []
for i in range(r2):
    row2 = []          
    for j in range(c2): 
        a2 = int(input())
        row2.append(a2) 
    m2.append(row2)
    
print("Matrix 1 : ")
for row in m1:
    for ele in row:
        print(ele, end=" ")
    print()

print("Matrix 2 : ")
for row2 in m2:
    for ele2 in row2:
        print(ele2, end=" ")
    print()
    
s=[]
for i in range(r1):
    row=[]
    for j in range(c1):
        row.append(m1[i][j]+m2[i][j])
    s.append(row)
    
print("Sum: ")
for i in s:
    for j in i:
        print(j, end=" ")
    print()


mul=[]
for i in range(r1):
    z=[]
    for j in range(c2):
        sum1=0
        for k in range(c1):
            sum1+=m1[i][k]*m2[k][j]
        z.append(sum1)
    mul.append(z)
        
print("Product: ")
for i in mul:
    for j in i:
        print(j, end=" ")
    print()
        
