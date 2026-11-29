'''Write a function find_lcm_hcf(a, b) that returns both the LCM and HCF of two numbers, using an 
iterative approach (a loop), where the LCM is calculated using the formula LCM(a, b) = (a × b) / 
HCF(a, b). Do not use recursion or Python's built-in math.gcd()/math.lcm() functions.'''

def find_lcm_hcf(a, b):
    if a>b:
        c=a
    else:
        c=b
    for i in range(1,c+1):
        if (a%i==0 and b%i==0):
            d=i
    return d,(a*b)/d

a1=int(input("Enter 1st number"))
b1=int(input("Enter 2nd number"))
print(find_lcm_hcf(a1,b1))
