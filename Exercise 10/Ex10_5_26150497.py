'''5. Hospital Patient Record Management
A hospital maintains patient registration and appointment details for its outpatient department. The 
hospital wants to develop a Python program to manage patient information, search for patient records 
and generate reports. Consider the following patient details:
patients = {
 1001: ("Arun Kumar", 35, "Cardiology", 500),
 1002: ("Priya Sharma", 28, "Neurology", 600),
 1003: ("Karthik Raj", 45, "Orthopaedics", 400),
 1004: ("Meena Devi", 32, "Cardiology", 500),
 1005: ("Rahul Kumar", 50, "Neurology", 600)
}
a) Display all patient records and display the names of patients registered under a particular 
department.
b) Calculate the total consultation fees collected by the hospital and identify the patient paying the 
highest consultation fee.
c) Accept a Patient ID from the user and display the corresponding patient details.
d) Allow the user to add a new patient record to the dictionary.
e) Write all patient records into patient_records.txt. Read the contents of the file and display the 
records. Accept a department name and write the details of patients belonging to that department 
into a separate file named department_report.txt.'''

a = {
    1001: ("Arun Kumar", 35, "Cardiology", 500),
    1002: ("Priya Sharma", 28, "Neurology", 600),
    1003: ("Karthik Raj", 45, "Orthopaedics", 400),
    1004: ("Meena Devi", 32, "Cardiology", 500),
    1005: ("Rahul Kumar", 50, "Neurology", 600)}

print("Patient records")

for b in a:
    print(b, a[b])

c = input("\nEnter Department Name: ")

print("\nPatients in ", c)

for b in a:
    if a[b][2].lower() == c.lower():
        print(a[b][0])

d = 0

for b in a:
    d = d + a[b][3]

print("\nTotal Consultation Fees:", d)

e = max(a, key=lambda x: a[x][3])

print("Highest Consultation Fee Patient:", a[e][0])
print("Fee:", a[e][3])

f = int(input("\nEnter Patient ID: "))

if f in a:
    print("Patient Details:", a[f])
else:
    print("Patient not found")

g = int(input("\nEnter New Patient ID: "))
h = input("Enter Patient Name: ")
i = int(input("Enter Age: "))
j = input("Enter Department: ")
k = int(input("Enter Consultation Fee: "))

a[g] = (h, i, j, k)

print("\nUpdated patient records ; ")

for b in a:
    print(b, a[b])

l = open("patient_records.txt", "w")

for b in a:
    l.write(str(b) + " : " + str(a[b]) + "\n")

l.close()

l = open("patient_records.txt", "r")

print("\nPatient file contents :")
print(l.read())

l.close()

m = input("\nEnter Department for Report: ")

n = open("department_report.txt", "w")

for b in a:
    if a[b][2].lower() == m.lower():
        n.write(str(b) + " : " + str(a[b]) + "\n")

n.close()

print("\nDepartment report created successfully.")
