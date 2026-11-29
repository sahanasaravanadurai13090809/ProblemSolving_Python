'''
Write a program that reads the three sides of a triangle. First check whether the sides can actually form a valid 
triangle (the sum of any two sides must be greater than the third side). If valid, classify the triangle as 
equilateral, isosceles, or scalene; if not valid, display an appropriate message'''

a=int(input("Enter first side of a triangle"))
b=int(input("Enter second side of a triangle"))
c=int(input("Enter third side of a triangle"))
if(a+b>c and b+c>a and c+a>b):
    if(a==b and b==c and c==a):
        print("Equilateral triangle")
    elif(a==b or b==c or c==a):
        print("Isosceles triangle")
    else:
        print("Scalene triangle")
else :
    print("Not a triangle")
        
