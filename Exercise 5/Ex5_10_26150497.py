'''A railway application stores the schedule of trains operating from a station using a nested tuple. 
Each inner tuple contains the train number, train name, destination, and departure time.
trains = (
 (12601, "Chennai Express", "Bengaluru", "06:00"),
 (12602, "Coastal Express", "Hyderabad", "08:30"),
 (12603, "City Express", "Coimbatore", "10:15"),
 (12604, "Intercity Express", "Madurai", "14:00")
)
Write a Python program to perform the following operations:
a) Display the train name and destination of the first train.
b) Display the complete details of the third train using indexing.
c) Unpack the details of each train into separate variables and display them in a meaningful 
format.
d) Ask the user to enter a destination and display the details of the train travelling to that 
destination.
e) Display the train numbers of all trains using the nested tuple.
f) Display the total number of trains in the schedule.'''

trains = ((12601, "Chennai Express", "Bengaluru", "06:00"),(12602, "Coastal Express", "Hyderabad", "08:30"),(12603, "City Express", "Coimbatore", "10:15"),(12604, "Intercity Express", "Madurai", "14:00"))
a=trains[0]
print("Train name : ",a[1])
print("Destination: ",a[2])
print()
b=trains[2]
print("Train number : ",b[0])
print("Train name: ",b[1])
print("Destination : ",b[2])
print("Departure time: ",b[3])
print()
c=trains[1]
d=trains[3]
a1,a2,a3,a4=a
print("TRAIN NUMBER 1")
print("Train number : ",a1)
print("Train name: ",a2)
print("Destination : ",a3)
print("Departure time: ",a4)
print()
c1,c2,c3,c4=c
print("TRAIN NUMBER 2")
print("Train number : ",c1)
print("Train name: ",c2)
print("Destination : ",c3)
print("Departure time: ",c4)
print()
b1,b2,b3,b4=b
print("TRAIN NUMBER 3")
print("Train number : ",b1)
print("Train name: ",b2)
print("Destination : ",b3)
print("Departure time: ",b4)
print()
d1,d2,d3,d4=d
print("TRAIN NUMBER 4")
print("Train number : ",d1)
print("Train name: ",d2)
print("Destination : ",d3)
print("Departure time: ",d4)
print()
place=input("Enter the destination")
if place=="Bengaluru":
    print("TRAIN NUMBER 1")
    print("Train number : ",a1)
    print("Train name: ",a2)
    print("Destination : ",a3)
    print("Departure time: ",a4)
    print()
elif place=="Hyderabad":
    print("TRAIN NUMBER 2")
    print("Train number : ",c1)
    print("Train name: ",c2)
    print("Destination : ",c3)
    print("Departure time: ",c4)
    print()
elif place=="Coimbatore":
    print("TRAIN NUMBER 3")
    print("Train number : ",b1)
    print("Train name: ",b2)
    print("Destination : ",b3)
    print("Departure time: ",b4)
    print()
elif place=="Madurai":
    print("TRAIN NUMBER 4")
    print("Train number : ",d1)
    print("Train name: ",d2)
    print("Destination : ",d3)
    print("Departure time: ",d4)
    print()
else:
    print("Invalid choice")

