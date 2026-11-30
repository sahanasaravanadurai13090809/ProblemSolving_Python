'''2. Shopping Bill Calculation
An online shopping application accepts customer and product details through command-line 
arguments. The application calculates the total purchase amount and applies a discount based on the 
purchase value. Write a Python program to perform the following operations:
a) Accept the customer name, product name, unit price and quantity through command-line 
arguments.
b) Display the customer name, product name, unit price and quantity.
c) Calculate the total purchase amount.
d) Apply a discount based on the following conditions: Purchase amount ≥ ₹10,000 – 15% discount; 
Purchase amount ≥ ₹5,000 – 10% discount; Purchase amount ≥ ₹2,000 – 5% discount; otherwise, 
no discount.
e) Calculate the final bill amount after applying the discount.
f) Display the customer details, purchase amount, discount amount and final bill amount'''

import sys
a = sys.argv[1]
b = sys.argv[2]
c = float(sys.argv[3])
d = int(sys.argv[4])

e = c * d

if e >= 10000:
    f = e * 15 / 100
elif e >= 5000:
    f = e * 10 / 100
elif e >= 2000:
    f = e * 5 / 100
else:
    f = 0

g = e - f

print("SHOPPING BILL")
print("Customer Name:", a)
print("Product Name:", b)
print("Unit Price:", c)
print("Quantity:", d)
print("Purchase Amount:", e)
print("Discount Amount:", f)
print("Final Bill Amount:", g)
