a=int(input("Enter a number"))
b=a
d=0
s=0
while(b>0):
    d=b%10
    s=(s*10)+d
    b=b//10
if s==a:
    print("Palindrome")
else :
    print("Not palindrome")
