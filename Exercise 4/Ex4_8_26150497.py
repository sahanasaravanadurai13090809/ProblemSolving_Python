'''Write a Python program for a university portal to validate an email address entered by a student.
The email address should:
• Remove leading and trailing spaces. 
• Be converted to lowercase. 
• End with one of the following domains: 
o @snuchennai.edu.in 
o @snu.edu.in'''


email = input("Enter your email address: ")

email = email.strip().lower()

if email.endswith("@snuchennai.edu.in") or email.endswith("@snu.edu.in"):
    print("Valid email address")
else:
    print("Invalid email address")
