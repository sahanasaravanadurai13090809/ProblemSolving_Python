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
 'February', 'February', 'February', 'February']}
df = pd.DataFrame(data)
5) Grouping and Aggregation
a) Group the consumer records based on the Area column using groupby().
b) Calculate the average electricity consumption in each area.
c) Calculate the total electricity units consumed during each billing month.
d) Count the number of consumer records in each area.
e) Use agg() to calculate the average and maximum electricity consumption and the total bill 
amount for each area in a single operation.'''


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
a = df.groupby('Area')
print("Grouped Records:")
print(a.groups)
b = df.groupby('Area')['Units_Consumed'].mean()
print("Average Consumption in Each Area:")
print(b)
c = df.groupby('Billing_Month')['Units_Consumed'].sum()
print("Total Units Consumed in Each Month:")
print(c)
d = df.groupby('Area').size()
print("Number of Consumers in Each Area:")
print(d)
e = df.groupby('Area').agg({
    'Units_Consumed': ['mean', 'max'],
    'Bill_Amount': 'sum'})
print("Aggregation Results:")
print(e)
