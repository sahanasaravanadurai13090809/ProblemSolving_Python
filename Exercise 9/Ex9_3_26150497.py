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
2) Data Manipulation – Update, Insert and Delete Operations
a) Update the electricity consumption of consumer 103 to 200 units.
b) Insert a new column named Revised_Bill and calculate the revised bill by adding a 5% 
additional charge to the existing Bill_Amount.
c) Add a new consumer record with the following details: Consumer_ID – 108; Consumer_Name 
– Lakshmi; Area – Velachery; Units_Consumed – 300; Bill_Amount – 1500; Billing_Month –
February.
d) Update the billing month of consumer 104 from January to February.
e) Delete the Consumer_ID column from the DataFrame.'''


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
a = 200
df.loc[df['Consumer_ID'] == 103, 'Units_Consumed'] = a
print("After Updating Units:")
print(df)
b = df['Bill_Amount'] * 1.05
df['Revised_Bill'] = b
print("After Adding Revised Bill:")
print(df)
c = [108, 'Lakshmi', 'Velachery', 300, 1500, 'February', 1575]
df.loc[len(df)] = c
print("After Adding New Consumer:")
print(df)
d = 'February'
df.loc[df['Consumer_ID'] == 104, 'Billing_Month'] = d
print("After Updating Billing Month:")
print(df)
e = df.drop('Consumer_ID', axis=1)
print("sAfter Deleting Consumer_ID Column:")
print(e)
