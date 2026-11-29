'''The Chennai Traffic Management Department collects the number of vehicles passing through five 
important junctions during four different time intervals. The data is stored in a NumPy array.
The department wants to analyse traffic density, identify congested junctions, compare traffic 
across time intervals, and identify the busiest junction.
import numpy as np
traffic = np.array([
 [120, 150, 180, 220],
 [250, 280, 300, 350],
 [90, 110, 130, 150],
 [320, 350, 380, 420],
 [180, 200, 220, 250]])
junctions = np.array([
 "T Nagar",
 "Guindy",
 "Adyar",
 "Anna Salai",
 "Velachery"])
time_slots = np.array([
 "8-9 AM",
 "9-10 AM",
 "10-11 AM",
 "11-12 PM"])
1. Display the number of dimensions, shape, size and data type of the traffic array.
2. Display the vehicle count recorded at all junctions during the 10–11 AM time slot.
3. Display the traffic data recorded at Guindy during all four time slots.
4. Display the vehicle counts recorded during the first two time slots at all junctions.
5. Calculate the total number of vehicles recorded at each junction.
6. Calculate the average number of vehicles recorded at each junction.
7. Calculate the total number of vehicles recorded across all junctions during each time slot.
8. Calculate the total traffic count by adding 50 vehicles to every recorded value, representing 
an updated hypothetical traffic estimate.
9. Identify all traffic readings greater than 300.
10. Identify the junctions whose total vehicle count exceeds 1,000.
11. Identify the junction with the highest and lowest total traffic.
12. Display the junctions in ascending order of their total traffic.
13. Display the corresponding junction indices in descending order of total traffic.
14. Identify the unique vehicle counts present in the dataset.
15. Identify the time slot with the highest overall traffic.
16. Display all junctions where the average vehicle count exceeds 250.
17. Find the position (row and column) of the highest traffic reading.
18. If a new junction is added with vehicle counts [140, 160, 190, 210], incorporate it into 
the existing dataset and update the junction names.'''


import numpy as np
traffic = np.array([
    [120, 150, 180, 220],
    [250, 280, 300, 350],
    [90, 110, 130, 150],
    [320, 350, 380, 420],
    [180, 200, 220, 250]])
junctions = np.array([
    "T Nagar",
    "Guindy",
    "Adyar",
    "Anna Salai",
    "Velachery"])
time_slots = np.array([
    "8-9 AM",
    "9-10 AM",
    "10-11 AM",
    "11-12 PM"])

print("Dimensions:", traffic.ndim)
print("Shape:", traffic.shape)
print("Size:", traffic.size)
print("Data type:", traffic.dtype)

print(traffic[:, 2])

print(traffic[1, :])

print(traffic[:, 0:2])

total = np.sum(traffic, axis=1)
print(total)

average = np.mean(traffic, axis=1)
print(average)

total = np.sum(traffic, axis=0)
print(total)

updated = traffic + 50
print(updated)

print(traffic[traffic > 300])

total = np.sum(traffic, axis=1)
print(junctions[total > 1000])

total = np.sum(traffic, axis=1)
high = np.argmax(total)
low = np.argmin(total)
print("Highest:", junctions[high])
print("Lowest:", junctions[low])

total = np.sum(traffic, axis=1)
order = np.argsort(total)
print(junctions[order])

total = np.sum(traffic, axis=1)
order = np.argsort(total)[::-1]
print(order)

print(np.unique(traffic))

total = np.sum(traffic, axis=0)
maximum = np.argmax(total)
print(time_slots[maximum])

average = np.mean(traffic, axis=1)
print(junctions[average > 250])

maximum = np.argmax(traffic)
row = maximum // traffic.shape[1]
column = maximum % traffic.shape[1]
print("Row:", row)
print("Column:", column)
print("Highest traffic:", traffic[row, column])

new = np.array([[140, 160, 190, 210]])
traffic = np.vstack((traffic, new))
junctions = np.append(junctions, "Tambaram")
print("Updated traffic:")
print(traffic)
print("Updated junctions:")
print(junctions)
