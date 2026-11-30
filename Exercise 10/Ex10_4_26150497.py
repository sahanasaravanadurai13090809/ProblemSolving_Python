'''4. Travel Expense Tracker
A group of students participating in a technical symposium in another city records their daily expenses 
during the trip. The expenses include food, transport, accommodation and shopping. Develop a Python 
program to organise and analyse the expenses. Consider the following expense records:
expenses = [
 ("Food", 450),
 ("Transport", 300),
 ("Accommodation", 1500),
 ("Shopping", 800),
 ("Food", 250),
 ("Transport", 200),
 ("Food", 350)
]
a) Display all expense records and calculate the total expenditure during the trip.
b) Create a dictionary to store the total expenditure under each expense category, accumulating 
amounts when a category occurs more than once.
c) Display the category-wise expenditure and identify the category with the highest expenditure.
d) Accept an expense category from the user and display the total amount spent under that category.
e) Write the expense records and category-wise expenditure summary into travel_expenses.txt. Read 
the file and display the stored details.'''

a = [
    ("Food", 450),
    ("Transport", 300),
    ("Accommodation", 1500),
    ("Shopping", 800),
    ("Food", 250),
    ("Transport", 200),
    ("Food", 350)]

b = 0
c = {}

print("Expense records ")

for d in a:
    print(d)
    b = b + d[1]

    if d[0] in c:
        c[d[0]] = c[d[0]] + d[1]
    else:
        c[d[0]] = d[1]

print("Total Expenditure:", b)

print("Category-wise Expenditure :")

for d in c:
    print(d, ":", c[d])

e = max(c, key=c.get)

print("\nHighest Expense Category:", e)
print("Amount:", c[e])

f = input("\nEnter Expense Category: ")

if f in c:
    print("Total Amount:", c[f])
else:
    print("Category not found")

g = open("travel_expenses.txt", "w")

g.write("Expense records\n")

for d in a:
    g.write(str(d) + "\n")

g.write("\nCategory-wise Expenditure\n")

for d in c:
    g.write(d + ": " + str(c[d]) + "\n")

g.write("\nTotal Expenditure: " + str(b))

g.close()

g = open("travel_expenses.txt", "r")

print("\nFile contents :")
print(g.read())

g.close()
