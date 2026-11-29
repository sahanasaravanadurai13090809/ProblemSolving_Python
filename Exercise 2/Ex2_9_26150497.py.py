'''Write a program to print all the prime numbers between 1 and 500'''
for i in range(1,501):
    c=0
    for j in range(1,i+1):
        if(i%j==0):
            c=c+1
    if(c==2):
        print(i)
