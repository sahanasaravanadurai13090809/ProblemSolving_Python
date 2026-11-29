'''Write a Python program to read a string and replace every occurrence of character a with * without 
using the built-in replace() method.
Input: banana
Output: b*n*n*'''


a=input("Enter")
s=""
for i in a:
    if i=="a" or i=="A":
        s=s+"*"
    else:
        s=s+i
print("New word : " , s)
