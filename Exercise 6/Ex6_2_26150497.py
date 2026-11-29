'''Consider the following dictionary:
student = {"Name": "Priya", "Age": 19, "Department": "CSE", "Mark": 92}
a) Display all keys and values separately.
b) Display all key-value pairs using items().
c) Use a for loop to display each entry in the format Name : Priya'''

student = {"Name": "Priya", "Age": 19, "Department": "CSE", "Mark": 92}
print(student.keys())
print(student.values())
for i,j in student.items():
    print (i,":", j)
for i,j in student.items():
    print (f'The key is {i} and vaue is {j}')
