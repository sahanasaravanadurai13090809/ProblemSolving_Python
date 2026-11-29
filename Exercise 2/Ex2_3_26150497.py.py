'''
Ask the user to enter marks scored in four subjects. Compute the total and percentage, then display a grade 
based on the following criteria:
percentage ≥ 90 -- Grade A
80 ≤ percentage < 90 -- Grade B
70 ≤ percentage < 80 -- Grade C
60 ≤ percentage < 70 -- Grade D
percentage < 60 -- Fail
'''
A=int(input("Enter mark in 1st subject"))
B=int(input("Enter mark in 2nd subject"))
C=int(input("Enter mark in 3rd subject"))
D=int(input("Enter mark in 4th subject"))
per=(A+B+C+D)/400
if(per>=90):
    print("Grade A")
elif(80<=per<90):
    print("Grade B")
elif(70<=per<80):
    print("Grade C")
elif(60<=per<70):
    print("Grade D")
else:
    print("Fail")
total=A+B+C+D
print("Total is ",total)
