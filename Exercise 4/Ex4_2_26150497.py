'''Write a Python program to read a string from the user and check whether the string is a palindrome.'''
print("Enter a string")
a=input()
s=""
for i in a:
    s=i+s
if a==s:
    print("Palindrome")
else:
    print("Not palindrome")
