'''
Write a Python program to calculate the distance and midpoint between two points (x1, 
y1) and (x2, y2). Distance = sqrt( (x2 − x1)² + (y2 − y1)² ), Midpoint = ( (x1 + x2) / 2 , 
(y1 + y2) / 2 )
'''


x1=int(input("Enter x1"))
y1=int(input("Enter y1"))
x2=int(input("Enter x2"))
y2=int(input("Enter y2"))
dis=float((((x2-x1)**2)+((y2-y1)**2))**0.5)
midx=float((x1+x2)/2)
midy=float((y1+y2)/2)
print(dis)
print(midx,end=",")
print(midy)

