'''An electricity board monitors the daily electricity consumption of five households over four 
consecutive days. The department wants to analyse consumption patterns,
identify highconsumption households and prepare data for energy conservation initiatives.
consumption = np.array([
 [12, 15, 14, 18],
 [20, 22, 19, 25],
 [8, 10, 9, 11],
 [25, 28, 30, 27],
 [15, 17, 16, 19]])
a) Display the dimensions, shape, size and data type of the consumption array.
b) Extract the consumption records of the fourth household and the readings recorded on the first 
two days for all households.
c) Add the consumption records of a new household [18, 20, 22, 24] to the existing dataset.
d) Insert a new day's readings [16, 24, 12, 32, 20] into the updated dataset.
e) Remove the records of the third household from the original dataset and display the resulting 
array.
f) Identify the households whose consumption on any day was greater than 25 units.
g) Identify the household indices that have at least one consumption reading matching any of the 
values [10, 20, 30].'''

import numpy as np

consumption = np.array([
    [12, 15, 14, 18],
    [20, 22, 19, 25],
    [8, 10, 9, 11],
    [25, 28, 30, 27],
    [15, 17, 16, 19]
])

print(consumption.ndim)
print(consumption.shape)
print(consumption.size)
print(consumption.dtype)
print("Fourth household:", consumption[3, :])
print("First two days:", consumption[:, 0:2])

new = np.array([[18, 20, 22, 24]])
updated = np.vstack((consumption, new))
print(updated)

# Fixed: Provided 6 values to match the 6 rows in 'updated'
newday = np.array([16, 24, 12, 20, 18, 21])
updated = np.column_stack((updated, newday))
print(updated)

result = np.delete(consumption, 2, axis=0)
print(result)

result = np.where(np.any(consumption > 25, axis=1))
print(result)

values = [10, 20, 30]
result = np.where(np.isin(consumption, values).any(axis=1))
print(result)
