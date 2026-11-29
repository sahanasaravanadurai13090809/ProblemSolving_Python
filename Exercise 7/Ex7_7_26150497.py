'''Define a function sort_studentname() that reads student names from student.txt, sorts them 
alphabetically, and writes the sorted names to sortstudent.txt'''

def sort_studentname():
    f = open("student.txt", "r")
    s = f.readlines()
    s.sort()
    f1 = open("sortstudent.txt", "w")
    for i in s:
        f1.write(i)
sort_studentname()
