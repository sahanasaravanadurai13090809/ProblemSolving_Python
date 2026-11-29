'''Write a program to compute the sum of each of the following series up to n terms:
a) 2 + 4 + 6 + ··· + n terms
b) 1 + x²/2 + x³/3 + ··· + xⁿ/n
c) x − x²/2 + x³/3 − x⁴/4 + ··· up to n terms'''

n=int(input("Enter"))
x=int(input("Enter"))
s=0
for i in range(2,(2*n)+1,2)
    s+=i
print(s)


s1=1
for i in range(2,n+1,1)
    s1=s1+((x**i)/i)
print(s1)


s2=0
for i in range(1,n+1,1)
    s2=s2+ ((-1)** i+1)*((x**i)/i)
print(s2)
