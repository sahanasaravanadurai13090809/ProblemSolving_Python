'''A class has five students. The marks obtained by each student in three subjects are stored as a nested 
list, where each inner list represents the marks of one student.
marks = [
 [78, 85, 91],
 [62, 74, 69],
 [88, 92, 95],
 [45, 67, 58],
 [90, 81, 87]
]
Write a Python program to display the marks of each student, calculate and display the total marks 
obtained by each student, and calculate and display the average marks obtained by each student.'''

marks = [[78, 85, 91],[62, 74, 69],[88, 92, 95],[45, 67, 58],[90, 81, 87]]

for i in range(0,len(marks)):
    print("Marks of student " , (i+1) , ":")
    print(marks[i])
    s=0
    for j in marks[i]:
        s+=j
    print("Total marks of student " , (i+1) , ":" , s)
    print("Average mark of student " , (i+1) , ":" , (s//3))
