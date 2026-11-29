'''Create a dictionary named student containing the details: Name – Arun, Age – 20, Department – IT, 
and Mark – 85.
a) Display the entire dictionary.
b) Display the student's name and mark.
c) Access the age using its key.
d) Use get() to access the key "Grade". Display a suitable message if the key does not exist.'''

student={"Name":"Arun" , "Age":"20" , "Department":"IT" ,"Mark":"85"}
for i,j in student.items():
    print (i,":", j)
print("Name : " , student["Name"])
print("Mark: " , student["Mark"])
print("Age : " , student["Age"])
print(student.get("grade" , "Key doesn't exist"))
