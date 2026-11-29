'''Given the following 3 × 2 matrix, write a Python program to find and display its transpose using list 
comprehension. The program should display both the original matrix and the resultant transpose.
matrix = [
 [1, 2],
 [3, 4],
 [5, 6]
]
Expected Output:
[1, 3, 5]
[2, 4, 6]'''

r1=int(input("Row 1"))
c1=int(input("Column 1"))
m1 = []
for i in range(r1):
    row = []          
    for j in range(c1): 
        a = int(input())
        row.append(a) 
    m1.append(row)

print("Matrix: ")
for i in m1:
    for j in i:
        print(j, end=" ")
    print()

    
tr=[] 
for i in range(c1):
    l=[]
    for j in range(r1):
        l.append(m1[j][i])
    tr.append(l)


print("Transpose: ")
for i in tr:
    for j in i:
        print(j, end=" ")
    print()
