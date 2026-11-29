''' Write a Python program using a while loop that repeatedly asks the user to enter a number. For each number 
entered, the program should update running counts of: how many numbers were even, how many were odd, 
how many were positive, and how many were negative. The user should be able to type “exit” at any point 
instead of a number to stop entering values, after which the program should display all four counts along with 
the total number of values entered.'''

a=input("If you want to continue, then give yes . If you don't want to , then give exit")
e=0
o=0
p=0
n=0
while( a!="exit" ):
    b=int(input("Enter a number"))
    if(b%2==0):
        e=e+1
    else :
        o=o+1
    if(b<0):
        n=n+1
    else:
        p=p+1
    a=input("If you want to continue, then give yes . If you don't want to , then give exit")
    if(a=="exit"):
        break
print(e)
print(o)
print(p)
print(n)





