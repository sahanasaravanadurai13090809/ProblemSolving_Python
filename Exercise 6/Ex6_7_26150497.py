'''Consider the following dictionary:
products = {"Laptop": 55000, "Mouse": 700, "Keyboard": 1500, "Monitor": 12000, 
"Webcam": 2500}
a) Sort the dictionary by product name in ascending order.
b) Sort it by product name in descending order.
c) Sort it by price in ascending order.
d) Sort it by price in descending order.
e) Display the most expensive and least expensive products.'''

products = {
    "Laptop": 55000,
    "Mouse": 700,
    "Keyboard": 1500,
    "Monitor": 12000,
    "Webcam": 2500
}

a = dict(sorted(products.items()))
print("Ascending Order by Name:", a)
b = dict(sorted(products.items(), reverse=True))
print("Descending Order by Name:", b)
c = dict(sorted(products.items(), key=lambda x: x[1]))
print("Ascending Order by Price:", c)
d = dict(sorted(products.items(), key=lambda x: x[1], reverse=True))
print("Descending Order by Price:", d)

max=products["Laptop"]
min=products["Laptop"]
for i in products.values():
  if i>max : 
    max=i
  if i<min:
    min=i
print("Maximum price: " ,max)
print("Minimum price: " ,min)
