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
1) DataFrame Creation and Inspection
a) Create a Pandas DataFrame using the given dictionary.
b) Display all the column names in the DataFrame.
c) Display the dimensions of the DataFrame and identify the number of rows and columns.
d) Display the first five and last three records of the DataFrame.
e) Display the data types of all columns and generate descriptive statistical information using 
describe().
f) Retrieve the Consumer_Name, Area and Units_Consumed columns.
g) Display the records of consumers whose electricity consumption is greater than 200 units.'''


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
a = df
print("DataFrame:")
print(a)
b = df.columns
print("Column Names:")
print(b)
c = df.shape
print("Dimensions:")
print(c)
d = df.head(5)
e = df.tail(3)
print("First Five Records:")
print(d)
print("Last Three Records:")
print(e)
f = df.dtypes
g = df.describe()
print("Data Types:")
print(f)
print("Descriptive Statistics:")
print(g)
h = df[['Consumer_Name', 'Area', 'Units_Consumed']]
print("Selected Columns:")
print(h)
i = df[df['Units_Consumed'] > 200]
print("Consumers Consuming More Than 200 Units:")
print(i)
