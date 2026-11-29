'''Write a recursive function hcf_recursive(a, b) to find the HCF of two numbers using the Euclidean 
algorithm. Using this function, write another function lcm_hcf_recursive(a, b) that returns both the 
LCM and HCF '''

def hcf_recursive(a, b):
    if b==0:
        return a
    else:
        return hcf_recursive(b,a%b)
a=int(input("Enter 1st number"))
b=int(input("Enter 2nd number"))
hcf=hcf_recursive(a, b)
lcm=a*b/hcf
print("HCF:" , hcf)
print("LCM:" , lcm)
