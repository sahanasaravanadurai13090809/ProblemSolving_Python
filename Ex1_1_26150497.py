
'''
. Priya wants to deposit ₹75,000 in a bank's fixed deposit scheme that offers a simple 
annual interest rate (R) of 7.5% for a period (T) of 3 years. Compute the Simple Interest 
(SI) she will earn at the end of 3 years and calculate the Maturity Amount (MA) she will 
receive.
a. Identify the inputs required to solve the problem.
b. Devise a solution and represent the same using flowchart.
c. Develop a program to compute the simple interest and the maturity amount for the 
given deposit
'''

p=float(input("Enter principe amount")) # Principle amount
n=float(input("Enter number of years")) # Number of years
r=0.2                                   # Rate of interest
SI=(p*n*r)/100                          # Simple Interest
print("Simple interest" , SI)
ma=p+SI                                 # Matured amount
print("Matured amount" , ma)
