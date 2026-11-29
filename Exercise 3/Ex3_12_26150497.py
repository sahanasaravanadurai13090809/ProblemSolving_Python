'''Write a recursive function sum_of_multiples(n, divisor) that returns the sum of all numbers from 1 
to n that are divisible by divisor, computed recursively (no loops, no lists).
Example: sum_of_multiples(20, 3) is 3 + 6 + 9 + 12 + 15 + 18 = 63'''


def sum_of_multiples(n, divisor):
    if divisor > n:
        return 0
    else:
        return divisor + sum_of_multiples(n, divisor + h)

b = int(input("Enter number: "))
c = int(input("Enter divisor: "))
h = c
d = sum_of_multiples(b, c)
print(d)
