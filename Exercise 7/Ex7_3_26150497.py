f1 = open("code.txt", "r+")
f2 = open("recordcode.txt", "r+")
s=f1.readlines()
for i in s:
    if not i.startswith("#"):
        f2.write(i)
f1.seek(0,0)
f2.seek(0,0)
s1=f1.read()
s2=f2.read()
print("Contents of file Code:")
print(s1)
print("Contents of file recordcode:")
print(s2)

