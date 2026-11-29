'''Write a program that reads a sentence from the user and counts how many vowel it contains.'''

a=input("Enter")
v=0
for i in a:
    if(i=='a' or i=='e' or i=='i' or i=='o' or i=='u'):
        v+=1
print(v)
