'''
A digital electronics lab is teaching students how permission flags are stored and 
combined at the bit level in operating systems. Each permission (Read, Write, Execute) 
is represented as a bit, and two permission sets are given as integers a = 22 and b = 13.
Develop a program to compute the AND, OR, XOR, NOT, left shift and right shift of the 
given values, and use a bitwise operator to check whether a is an odd or even number.
(Hint: a & 1 gives 0 if a is even and 1 if a is odd)
'''

a=int(input("Enter 1st number"))
b=int(input("Enter 2nd number"))
print(a&b)
print(a|b)
print(not(6>=b))
print(a>>2)
print(a<<2)
print(b>>2)
print(b<<2)
if (not(a%2==0)) :
    print("odd")
else :
    print("even")
