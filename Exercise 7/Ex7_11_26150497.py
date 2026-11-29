'''A text file named attendance.txt stores student names and attendance percentages in the format 
Name,Percentage. The file contains the following records:
Arun,92
Priya,68
Kumar,75
Divya,55
Ravi,85
Swathi,78
Classify attendance as Good (85% or above), Warning (75% or above but below 85%), or Low 
Attendance (below 75%). Write a Python program to read the records, classify each student, display 
the student name, attendance percentage, and category, and count the number of students in each 
category. Write the records of students with low attendance to attendance_alerts.txt'''


g = 0
w = 0
l = 0
f = open("attendance.txt", "r")
s = f.read()
f.close()
s = s.split("\n")
f1 = open("attendance_alerts.txt", "w")
for i in s:
    a = i.split(",")
    name = a[0]
    percentage = int(a[1])
    if percentage >= 85:
        result = "Good"
        g = g + 1
    elif percentage >= 75:
        result = "Warning"
        w = w + 1
    else:
        result = "Low Attendance"
        l = l + 1
        f1.write(name + "," + str(percentage))
    print(name, percentage, result)
print("Good:", g)
print("Warning:", w)
print("Low Attendance:", l)
f1.close()
