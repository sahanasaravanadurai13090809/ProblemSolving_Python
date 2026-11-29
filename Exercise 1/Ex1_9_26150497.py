
'''
Write a program to convert lowercase characters to uppercase characters and print
(without using build in functions).
'''

a=input("Enter a sentence in lower case")
b=""
for ch in a:
    if 'a'<=ch<='z':
        b+=chr(ord(ch)-32)
print(b)
        
