'''A text file named secret.txt contains a secret message. Write a Python program to read the contents 
of secret.txt, reverse the order of the characters in the message, and write the reversed message to a 
new file named decoded.txt. Finally, read and display the contents of decoded.txt.'''

f=open("secret.txt" , "r")
s=f.read()
s1=""
for i in s:
    s1=i+s1
f1=open("decoded.txt" , "w")
f1.write(s1)
f1.close()
f1=open("decoded.txt" , "r")
s2=f1.read()
print(s2)
