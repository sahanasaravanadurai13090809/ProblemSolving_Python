'''An e-commerce company monitors the quantities of six products sold during a promotional 
campaign. The sales department wants to identify popular products, compare sales performance and 
determine which products need promotional attention.
sales = np.array([120, 85, 150, 60, 120, 200])
a) Display the sales data along with its dimensions, shape and size.
b) Display the sales quantities of the first three and last two products.
c) Calculate the total quantity of products sold and the difference between the highest and lowest 
sales quantities.
d) Arrange the sales quantities in ascending and descending order.
e) Identify the unique sales quantities and determine the indices of products arranged in ascending 
order of sales.
f) Display the sales quantities of products that sold more than 100 units.
g) Identify the indices of products whose sales were below 100 units and identify the products with 
the highest and lowest sales.'''

import numpy as np
sales=np.array([120,85,150,60,120,200])
print(sales.ndim)
print(sales.shape)
print(sales.size)

for i in range(0,6) :
    if i==3:
        print("")
    else:
       print(sales[i])
       
print(np.sum(sales))
print(np.max(sales)-np.min(sales))

print("Ascending order : " , np.sort(sales))
print("Descending order : " ,np.sort(sales)[::-1])

print("Unique sales quantities : ",np.unique(sales))
print("Indices of products arranged in ascending order of sales. : " ,np.argsort(sales))
print("Sales quantities of products that sold more than 100 units : " ,sales[sales>100])
print("Indices of products whose sales were below 100 units : " , np.where(sales<100))
print("The products with the highest and lowest sales : " , np.where(sales==np.max(sales)) , np.where(sales==np.min(sales)))
