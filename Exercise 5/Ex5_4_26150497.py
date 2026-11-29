'''a) A data analyst wants to generate different groups of numbers from a given range. Write a 
Python program using list comprehension to create the following lists:
• A list containing numbers from 1 to 50.
• A list containing only the even numbers from 1 to 50.
b) An online store maintains the prices of products in a list. Write a Python program using list 
comprehension to perform the following tasks.
prices = [250, 799, 1200, 450, 999, 1500, 350, 2000]
• Create a list containing only products priced above ₹1000.
• Create a list containing prices after applying a 10% discount.'''


numbers = [i for i in range(1, 51)]
even_numbers = [i for i in range(1, 51) if i % 2 == 0]

print("Numbers from 1 to 50:", numbers)
print("Even numbers from 1 to 50:", even_numbers)

prices = [250, 799, 1200, 450, 999, 1500, 350, 2000]
ab = [i for i in prices if i >1000]
ab1=[]
print(ab)
for i in ab:
    ab1.append(i-(i*0.1))

print(ab1)
