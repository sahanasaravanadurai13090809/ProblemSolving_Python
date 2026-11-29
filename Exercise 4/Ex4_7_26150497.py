'''Write a Python program to read a sentence and find:
• Number of words 
• Longest word in the sentence 
Use appropriate built-in string methods.'''


a=input("Enter")
s=a.split(" ")
c=0
l=0
for i in s :
    l=l+1
    if len(i)>c:
        c=len(i)
        b=i
        
print ("Number of words : " , l)
print ("Longest word : " , b)
    
    
