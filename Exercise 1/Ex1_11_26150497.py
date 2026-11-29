'''
Write a Python program to find both roots of a quadratic equation ax² + bx + c = 0, for a 
= 2, b = 5, c = 7. (Hint: The roots may be complex, so use the cmath module
'''

import cmath

a = 2
b = 5
c = 7

discriminant = b**2 - 4*a*c

root1 = (-b + cmath.sqrt(discriminant)) / (2*a)
root2 = (-b - cmath.sqrt(discriminant)) / (2*a)

print("Root 1:", root1)
print("Root 2:", root2)
