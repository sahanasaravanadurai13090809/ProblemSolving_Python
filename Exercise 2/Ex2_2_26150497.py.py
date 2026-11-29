'''
A firm awards a festival bonus to its staff. Male employees receive a 6% bonus on their salary, while female 
employees receive a 12% bonus. Additionally, if an employee's salary is below Rs. 12,000/-, they receive an 
extra 3% bonus. Write a program that computes the bonus amount and prints the final salary after the bonus 
is added.
'''

a=int(input("Enter salary"))
b=input("Enter gender")
amt=0
if(b=="Male"):
    amt=a+(a*0.06)
else:
    amt=a+(a*0.12)
if(a<12000):
    if(b=="Male"):
        amt=a+(a*0.09)
    else:
        amt=a+(a*0.15)
print(amt)
