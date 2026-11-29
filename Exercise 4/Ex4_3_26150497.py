'''Write a Python program to read a string and a character from the user and find the number of times 
the character occurs in the string without using the built-in count() method.'''

a=input("Enter")
a1=a.upper()
for i in range (65,91):
    s=0
    for j in a1 :
        if(ord(j)==i):
            s=s+1
    if(s!=0):
        print (chr(i), " : " , s)
