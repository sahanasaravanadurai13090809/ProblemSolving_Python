'''Write a recursive function factorial(n) to calculate the factorial of a number. Using this function, 
calculate the sum of the series:
       1/1! + 2/2! + 3/3! + ............ +n/n! '''

def factorial(n):
    if n==0:
        return 1
    else:
        return n*factorial(n-1)
a=int(input("Enter"))
sum1=0
for i in range(1,a+1):
    sum1+=i/factorial(i)
print(sum1)
print(i)
