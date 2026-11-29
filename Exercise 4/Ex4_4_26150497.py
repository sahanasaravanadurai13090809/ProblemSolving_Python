'''Write a Python program to read a string and count the number of: Uppercase letters, Lowercase 
letters, Digits, Special characters'''

a=input("Enter")
u=0
l=0
al=0
s=0
d=0
for i in a:
    if(i.isalpha()):
        if(i.isupper()):
            u=u+1
        if(i.islower()):
            l=l+1
        al=al+1
    elif (i.isdigit()):
        d=d+1
    else:
        s=s+1
print("No. of uppercase letters : " , u)
print("No. of lowercase letters : " , l)
print("No. of alphabets: " ,al)
print("No. of numbers: " ,d)
print("No. of special characters: " ,s)
