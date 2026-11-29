'''A bookstore maintains the following dictionary:
books = {"Python": 450, "Java": 500, "C": 300}
a) Add C++ with a price of ₹400.
b) Update the price of Python to ₹480.
c) Remove C using pop().
d) Display the number of books and check whether Java is present.
e) Use update() to add SQL priced at ₹350.
f) Create a copy of the dictionary, clear the copied dictionary, and display it.'''

c=0
d=0
bd={}
books = {"Python": 450, "Java": 500, "C": 300}
books.update({"C++":400,"Python":480})
books.pop("C")
for i in books.items():
    c=c+1
for i,j  in books.items():
    if(i=="Java"):
        d=1
        break
if(d==1):
    print("Java is present")
else:
    print("Java is not present")
print("Number of books : " , c)
books.update({"SQL":350})
bd=books.copy()
for i,j in bd.items():
    print (i,":", j)
books.clear()
