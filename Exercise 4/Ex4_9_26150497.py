'''A document management system accepts only the following file types: .pdf,.docx.txt
Write a Python program to read a filename and check whether it has an allowed extension.'''


a = input("Enter the filename: ")

if a.endswith(".pdf") or a.endswith(".docx") or a.endswith(".txt"):
    print("Allowed file type")
else:
    print("Not an allowed file type")
