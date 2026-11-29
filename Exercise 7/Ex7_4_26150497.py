'''A text file t1.txt contains alphanumeric characters. Open the file in a suitable mode that allows both 
reading and writing without closing it between operations. Append lines to the file, read the 
complete contents, and count the uppercase letters, lowercase letters, and digits.'''

f = open("t1.txt", "r+")
f.seek(0, 2)
n = input("Enter a line to append: ")
f.write("\n" + n)
f.seek(0)
s = f.read()

u = 0
l = 0
d = 0

for i in s:
    if i.isupper():
        u+= 1
    elif i.islower():
        l+= 1
    elif i.isdigit():
        d+= 1
print(s)

print("Uppercase letters:", u)
print("Lowercase letters:", l)
print("Digits:", d)
f.close()
