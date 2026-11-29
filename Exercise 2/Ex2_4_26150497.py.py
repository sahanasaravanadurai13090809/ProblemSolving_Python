'''Write a program that takes a year as input and determines whether it is a leap year, applying the rule that a 
year divisible by 4 is a leap year unless it is a century year, in which case it must also be divisible by 400.'''

a=int(input("Enter a year"))
if(a%4==0):
    if(a%100==0):
        if(a%400==0):
            print("Leap year")
        else:
            print("Not a leap year")
    else:
        print("Leap year")
else:
    print("Not a leap year")
