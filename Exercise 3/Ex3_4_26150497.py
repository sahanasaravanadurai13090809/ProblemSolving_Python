'''Write a function statistics(*numbers) that accepts a variable number of numerical values and 
returns the total, average, maximum, and minimum, calculating each using a loop over the 
arguments directly (do not store intermediate values in a separate list).'''

def statistics(*numbers):
    s=0
    a=0
    av=0
    max1=numbers[0]
    min1=numbers[0] 
    for i in numbers :
        s=s+i
        a=a+1
        if i>max1:
            max1=i
        if i<min1:
            min1=i
    av=s/a
    return s,av,max1,min1
as1=eval(input("Enter"))
total,average,max2,min2 =statistics(*as1)
print(total)
print(average)
print(max2)
print(min2)
