'''A college stores student details and assessment marks:
students = { "101": {"Name": "Arun", "Python": {"CAT1": 80, "CAT2": 85},  "Java": {"CAT1": 75, "CAT2": 90} },
             "102": {"Name": "Priya","Python": {"CAT1": 92, "CAT2": 95}, "Java": {"CAT1": 88, "CAT2": 91} } }
a) Display all student details.
b) Display the Python CAT1 mark of student 101.
c) Update Priya's Java CAT2 mark to 96.
d) Add a new student with registration number 103 and assessment marks.
e) Calculate the total marks obtained by each student across all four assessments.
f) Display the student who obtained the highest total. '''

students = {
    "101": {
        "Name": "Arun",
        "Python": {"CAT1": 80, "CAT2": 85},
        "Java": {"CAT1": 75, "CAT2": 90}
    },
    "102": {
        "Name": "Priya",
        "Python": {"CAT1": 92, "CAT2": 95},
        "Java": {"CAT1": 88, "CAT2": 91}
    }
}

print("All Student Details:")
for i, j in students.items():
    print(i, j)

print("Python CAT1 mark of student 101:")
print(students["101"]["Python"]["CAT1"])

students["102"]["Java"]["CAT2"] = 96
print("Updated Priya's Java CAT2 mark:")
print(students["102"]["Java"]["CAT2"])

students["103"] = {
    "Name": "Kumar",
    "Python": {"CAT1": 85, "CAT2": 90},
    "Java": {"CAT1": 80, "CAT2": 88}
    }
print("New student added:")
print(students["103"])

print("Total Marks of Each Student:")
for i, j in students.items():
    k = j["Python"]["CAT1"] + j["Python"]["CAT2"]
    l = j["Java"]["CAT1"] + j["Java"]["CAT2"]
    m = k + l
    print(j["Name"], ":", m)

n = 0
o = ""

for i, j in students.items():
    k = j["Python"]["CAT1"] + j["Python"]["CAT2"]
    l = j["Java"]["CAT1"] + j["Java"]["CAT2"]
    m = k + l
    if m > n:
        n = m
        o = j["Name"]
print("Student with Highest Total:")
print(o, ":", n)
