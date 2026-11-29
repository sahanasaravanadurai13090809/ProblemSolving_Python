'''DataFrame – Electricity Consumption and EB Bill Analysis
A Tamil Nadu Electricity Board (TNEB) consumer record contains details of electricity consumption, 
billing amounts, consumer locations and billing months. Using this data frame, perform the Pandas 
operations given in question 2 to 5 to analyses and manage the records.
Dataset Creation
import pandas as pd
data = {
 'Consumer_ID': [101, 102, 103, 104, 105, 106, 106, 107],
 'Consumer_Name': ['Arun', 'Priya', 'Kumar', 'Divya',
 'Rahul', 'Meena', 'Meena', 'Suresh'],
 'Area': ['Adyar', 'Velachery', 'Tambaram', 'Adyar',
 'Velachery', 'Tambaram', 'Tambaram', 'Adyar'],
 'Units_Consumed': [250, None, 180, 320, None, 210, 210, 280],
 'Bill_Amount': [1250, 900, None, 1600, 1100, None, None, 1400],
 'Billing_Month': ['January', 'January', 'January', 'January',
 'February', 'February', 'February', 'February']
}
df = pd.DataFrame(data)
3) Statistical Operations
a) Calculate the average electricity consumption using mean().
b) Find the median electricity consumption using median().
c) Identify the maximum and minimum electricity consumption using max() and min().
d) Calculate the total electricity units consumed by all consumers using sum().
e) Calculate the average and total EB bill amount using appropriate statistical functions.
'''

import pandas as pd
data = {
    'Consumer_ID': [101, 102, 103, 104, 105, 106, 106, 107],
    'Consumer_Name': ['Arun', 'Priya', 'Kumar', 'Divya',
                      'Rahul', 'Meena', 'Meena', 'Suresh'],
    'Area': ['Adyar', 'Velachery', 'Tambaram', 'Adyar',
             'Velachery', 'Tambaram', 'Tambaram', 'Adyar'],
    'Units_Consumed': [250, None, 180, 320, None, 210, 210, 280],
    'Bill_Amount': [1250, 900, None, 1600, 1100, None, None, 1400],
    'Billing_Month': ['January', 'January', 'January', 'January',
                      'February', 'February', 'February', 'February']}
df = pd.DataFrame(data)
a = df['Units_Consumed'].mean()
print("Average Consumption:", a)
b = df['Units_Consumed'].median()
print("Median Consumption:", b)
c = df['Units_Consumed'].max()
d = df['Units_Consumed'].min()
print("Maximum Consumption:", c)
print("Minimum Consumption:", d)
e = df['Units_Consumed'].sum()
print("Total Units Consumed:", e)
f = df['Bill_Amount'].mean()
g = df['Bill_Amount'].sum()
print("Average EB Bill:", f)
print("Total EB Bill:", g)
