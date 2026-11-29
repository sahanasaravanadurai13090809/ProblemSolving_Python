'''A smart city monitoring system records the Air Quality Index (AQI) at four monitoring stations over five consecutive days. The environmental department wants to identify pollution hotspots and determine when pollution levels cross specified limits.
a= np.array([[85, 92, 110, 95, 105],
                     [120, 135, 128, 140, 132],
                      [65, 70, 75, 68, 72],
                     [155, 160, 148, 170, 165]])
a) Display the dimensions, shape and size of the AQI data.
b) Extract the AQI readings of the second monitoring station and the readings recorded on the fourth day across all stations.
c) Identify all AQI readings greater than 150.
d) Identify the row and column positions of all readings greater than 150.
e) Display the complete records of monitoring stations where at least one day's AQI reading exceeded 150.
f) Identify the monitoring station with the maximum individual AQI reading and display its complete five- d ay record.
g) Count the number of days on which each monitoring station recorded an AQI greater than 100. '''


import numpy as np
a = np.array([[85, 92, 110, 95, 105],
              [120, 135, 128, 140, 132],
              [65, 70, 75, 68, 72],
              [155, 160, 148, 170, 165]])
print(a.ndim)
print(a.shape)
print(a.size)

print(a[1])
print(a[:, 3])

print(a[a > 150])

positions = np.argwhere(a > 150)
print(positions)

for i in range(4):
    for j in range(5):
        if a[i][j] > 150:
            print(a[i])
            break
maxi = np.argmax(a)
row, col = np.unravel_index(maxi, a.shape)

print(np.max(a))
print(a[row])

count = np.sum(a > 100, axis=1)
print(count)
