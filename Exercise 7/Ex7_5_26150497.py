'''Write a Python program to read code.txt and display the Python keywords present in the file using 
the keyword module.'''

import keyword
f = open("code1.txt", "r")
s = f.read()
for i in keyword.kwlist:
    if i in s:
        print(i)
f.close()
