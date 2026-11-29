'''Course Registration Code Validation and Processing
A university course registration system uses course codes in the following format:
25IT1731
where the first two digits represent the year/batch, the next two characters represent the department 
code, and the last four digits represent the course number.
Write a Python program to read a course code from the user and perform the following operations:
1. Remove any leading and trailing spaces from the input.
2. Convert the course code to uppercase.
3. Validate the course code based on the following conditions:
o It must contain exactly 8 characters.
o The first two characters must be digits.
o The next two characters must be alphabets.
o The last four characters must be digits.
4. If the course code is invalid, display: Invalid Course Code
5. If the course code is valid:
o Display Valid Course Code.
o Extract and display the year/batch, department code, and course number.
o Display the message: Course registration details verified successfully.
Example:
Input: 25it1731
Output:
Valid Course Code
Year/Batch: 25
Department: IT
Course Number: 1731
Course registration details verified successfully.
****** '''



course = input("Enter course code: ")
course = course.strip().upper()
if (len(course) == 8 and
    course[0].isdigit() and
    course[1].isdigit() and
    course[2].isalpha() and
    course[3].isalpha() and
    course[4].isdigit() and
    course[5].isdigit() and
    course[6].isdigit() and
    course[7].isdigit()):

    print("Valid Course Code")
    print("Year/Batch:", course[0:2])
    print("Department:", course[2:4])
    print("Course Number:", course[4:8])
    print("Course registration details verified successfully.")

else:
    print("Invalid Course Code")
