'''Write the following functions for online shopping application:
• calculate_subtotal(*prices), accepts a variable number of product prices and returns the subtotal.
• calculate_discount(amount, discount=5), calculates discount using a default discount rate of 5%.
• calculate_tax(amount, tax_rate=18), calculates the GST using a default tax rate of 18%.
• generate_bill(...), returns the discount, tax, and final amount.
12 Write a recursive function sum_of_multiples(n, divisor) that retur'''


def calculate_subtotal(*prices):
    return sum(prices)

def calculate_discount(amount, discount=5):
    return amount * discount / 100


def calculate_tax(amount,rate=18):
    return amount * rate / 100


def generate_bill(*prices, discount=5, rate=18):
    subtotal = calculate_subtotal(*prices)
    
    discount_amount = calculate_discount(subtotal, discount)
    amount_discount = subtotal - discount_amount
    
    tax_amount = calculate_tax(amount_discount,rate)
    final_amount = amount_iscount + tax_amount
    
    return discount_amount, tax_amount, final_amount
a=eval(input("Enter"))
a1,b1,c1=generate_bill(*a)
print(a1[0])
print(b1[0])
print(c1[0])
