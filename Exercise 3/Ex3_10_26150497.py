''' Write a recursive function decimal_to_binary(n) to convert a positive decimal integer into its binary 
representation. Example: Input: 25, Output: 11001 '''

def decimal_to_binary(n):
    s=""
    if n<2:
        return str(n)
    else:
        s=str(n%2)
        return decimal_to_binary(n//2)+s
a=int(input("Enter"))
str=decimal_to_binary(a)
print(str)
