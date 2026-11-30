'''3. Sports Club Membership Management
A sports club maintains information about its members, including their names, membership IDs and 
the number of games played. The club wants to calculate membership fees based on the games played 
and maintain the member details in a file. Consider the following member records:
members = [
 (101, "Arun", 12),
 (102, "Priya", 8),
 (103, "Karthik", 15),
 (104, "Meena", 5),
 (105, "Rahul", 10)
]
a) Display all the member records.
b) Create a dictionary using Member ID as the key and the member name and games played as 
values.
c) Calculate the membership fee for each member at the rate of ₹100 per game.
d) Display the member name, number of games played and membership fee.
e) Identify and display the member who has played the maximum number of games.
f) Accept a Member ID from the user and display the corresponding member details and 
membership fee.
g) Write all member details and their calculated membership fees into a file named members.txt.
h) Read the contents of members.txt and display the stored member information.'''


a = [(101, "Arun", 12),
     (102, "Priya", 8),
     (103, "Karthik", 15),
     (104, "Meena", 5),
     (105, "Rahul", 10)]
print("Member records:")
for b in a:
    print(b)
c = {}
for b in a:
    c[b[0]] = (b[1], b[2])

print("Member dictionary :")
print(c)

print("membership fees:")

for b in a:
    d = b[2] * 100
    print("Name:", b[1])
    print("Games Played:", b[2])
    print("Membership Fee:", d)

e = max(a, key=lambda x: x[2])

print("Maximum games played:")
print("Name:", e[1])
print("Games:", e[2])

f = int(input("Enter Member ID: "))

if f in c:
    print("Name:", c[f][0])
    print("Games Played:", c[f][1])
    print("Membership Fee:", c[f][1] * 100)
else:
    print("Member not found")

g = open("members.txt", "w")

for b in a:
    h = b[2] * 100
    g.write(str(b) + " Fee: " + str(h) + "\n")

g.close()

g = open("members.txt", "r")

print("File contents :")
print(g.read())

g.close()
