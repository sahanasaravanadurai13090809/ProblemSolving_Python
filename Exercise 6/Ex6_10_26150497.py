'''Consider the following dictionary:
student_marks = {"Arun": 85,     "Priya": 92,     "Kavin": 85,     "Meena": 78,     "Divya": 92,     "Rahul": 88 }
Write a Python program to accept a mark from the user and perform a reverse lookup to display the names of all students who obtained that mark.
If no student has the given mark, display an appropriate message. Normal lookup ------> key to value , Reverse lookup --------> value to key'''

student_marks = {
    "Arun": 85,
    "Priya": 92,
    "Kavin": 85,
    "Meena": 78,
    "Divya": 92,
    "Rahul": 88
}

a = int(input("Enter a mark: "))
b = 0
for c, d in student_marks.items():
    if d == a:
        print(c)
        b = 1

if b == 0:
    print("No student obtained this mark.")
