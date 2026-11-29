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
4) Data Cleaning
a) Identify the missing values in the DataFrame using isnull().
b) Count the number of missing values in each column using isnull().sum().
c) Replace the missing values in the Units_Consumed column with the average electricity 
consumption using fillna().
d) Fill the missing values in the Bill_Amount column using forward filling with ffill().
e) Remove duplicate consumer records using drop_duplicates()'''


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
a = df.isnull()
print("Missing Values:")
print(a)
b = df.isnull().sum()
print("Count of Missing Values:")
print(b)
c = df['Units_Consumed'].mean()
df['Units_Consumed'] = df['Units_Consumed'].fillna(c)
print("After Filling Missing Units:")
print(df)
d = df['Bill_Amount'].ffill()
df['Bill_Amount'] = d
print("After Forward Filling Bill Amount:")
print(df)
e = df.drop_duplicates()
print("After Removing Duplicates:")
print(e)
