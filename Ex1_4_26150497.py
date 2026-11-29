'''
Write a Python program to convert a given duration in seconds into hours, minutes and 
seconds. Use the floor division (//) and modulus (%) operators. For example, if the 
duration is 9875 seconds, the program should display the equivalent hours, minutes and 
seconds
'''


inp=int(input("Enter number of seconds"))
hours=int(inp//3600)
rem=int(inp%3600)
mins=int(rem//60)
secs=int(rem%60)
print(hours)
print(mins)
print(secs)
