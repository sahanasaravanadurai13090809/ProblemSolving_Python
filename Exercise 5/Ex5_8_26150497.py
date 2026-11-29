'''includes the product name, category, price, and rating.
Write a Python program to create the following tuple:
product = ("Wireless Mouse", "Electronics", 799, 4.5)
Perform the following operations:
a) Display the product name and price using tuple indexing.
b) Display the category and rating using tuple slicing.
c) Ask the user to enter a value and check whether it is present in the tuple.
d) Display the number of elements in the tuple.
e) Unpack the tuple into separate variables and display the product details as a meaningful 
sentence.
f) Create another tuple containing the discount percentage and stock availability, and 
concatenate it with the product tuple to create a new tuple.'''


a=eval(input("Enter product,category,price,rating"))
print("Product: " , a[0])
car=a[1: :2]
print("Category : " ,car[0])
print("Rating : " ,car[1])
print("price : ",a[2])

v=input("Enter")
if v in [str[x] for x in a]:
    print("Found")
else:
    print("Not found")

hi=len(a)
print("Number of elements in the tuple : " , hi)

prod,cat,pri,rat=a
print("Product : " , prod)
print("Category : " , cat)
print("Price : " , pri)
print("Rating : " , rat)

