'''Write a Python program with the following functions:
count(n) – returns the number of digits in n, is_armstrong(n) – checks whether n is an Armstrong 
number. The function is_armstrong() should call count() to determine the number of digits, using 
only integer variables For example, 9474 is an Armstrong number because 9⁴ + 4⁴ + 7⁴ + 4⁴ = 9474.'''

def count(n):
    a=n
    b=0
    s=0
    while (a>0):
        b=a%10
        s=s+1
        a=a//10
    return s
def is_armstrong(n) :
    a2=n
    b2=0
    s2=0
    while (a2>0):
        b2=a2%10
        s2=s2+(b2**count(n))
        a2=a2//10
    return s2

a=int(input("Enter"))
b=is_armstrong(a)
if(b==a):
    print(" Armstrong number ")
else:
    print(" Not an armstrong number ")
