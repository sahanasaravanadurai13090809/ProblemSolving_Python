'''A college wants to develop a Python program to process the examination marks of a student using 
command-line arguments. Write a Python program to perform the following operations:
a) Accept the student's name, register number and marks in three subjects through command-line 
arguments.
b) Display the student details and the marks entered.
c) Calculate and display the total and average marks.
d) Determine whether the student has passed or failed. A student must score at least 40 marks in each 
subject to pass.
e) Assign a grade based on the average marks: Average ≥ 90 – Grade A, Average ≥ 75 – Grade B, 
Average ≥ 60 – Grade C, Average ≥ 40 – Grade D, otherwise Grade F.
f) Display the student details, total, average, result and grade in a properly formatted manner.'''

import sys
a = sys.argv[1]
b = sys.argv[2]
c = int(sys.argv[3])
d = int(sys.argv[4])
e = int(sys.argv[5])
f = c + d + e
g = f / 3
if c >= 40 and d >= 40 and e >= 40:
    h = "Pass"
else:
    h = "Fail"

if g >= 90:
    i = "A"
elif g >= 75:
    i = "B"
elif g >= 60:
    i = "C"
elif g >= 40:
    i = "D"
else:
    i = "F"

print("STUDENT RESULT")
print("Name:", a)
print("Register Number:", b)
print("Subject 1:", c)
print("Subject 2:", d)
print("Subject 3:", e)
print("Total:", f)
print("Average:", g)
print("Result:", h)
print("Grade:", i)
