'''Write a Python program to check whether a given password is strong.
A password is considered strong if it contains:
• At least 8 characters 
• At least one uppercase letter 
• At least one lowercase letter 
• At least one digit 
• At least one special character 
Display the requirements that are missing if the password is weak'''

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
if (len(a)>=8):
    if(u!=0):
        if(l!=0):
            if(d!=0):
                if(s!=0):
                    print("Password is strong")
                else:
                    print("Use a special character")
            else:
                print("Use a digit")
        else:
            print("Use a lowercase character")
    else:
        print("Use a uppercase character")
else:
    print("Use atleast 8 characters")
        
