'''A fitness centre records the calories burned by five members during four different workout sessions. The management wants to compare workout performance and identify members who consistently perform well.
c= np.array([[250, 300, 280, 350],
                                  [180, 220, 200, 240],
                                  [400, 380, 420, 450], 
                                  [150, 170, 160, 190],
                                  [320, 340, 310, 360]
                                                                     ])
a) Display the dimensions, shape, size and data type of the recorded data.
b) Extract the calorie values of the third member across all workout sessions and the values recorded during the first two sessions for all members.
c) Calculate the total calories burned by each member.
d) Identify the member who burned the maximum total calories and the member who burned theminimum total calories.
e) Calculate the total calories burned by all members during each workout session and identify the session with the highest total.
f) Display the complete workout records of members whose total calorie expenditure exceeded  1200.
g) Identify the workout session in which the highest individual calorie expenditure was recorded, along with the corresponding member index.'''



import numpy as np
c= np.array([[250, 300, 280, 350],
                                  [180, 220, 200, 240],
                                  [400, 380, 420, 450], 
                                  [150, 170, 160, 190],
                                  [320, 340, 310, 360]])
print(c.ndim)
print(c.shape)
print(c.size)
print("Data type:", c.dtype)

print("The calorie values of the third member across all workout sessions : " , c[2])
print( "The values recorded during the first two sessions for all members : " , c[0:5:1, 0:2:1])
a=np.sum(c,axis=1)
print(a)
print("The member who burned the maximum total calories :  ", np.where(a==np.max(a)))
print("The member who burned the minium total calories :  ", np.where(a==np.min(a)))
b=np.sum(c,axis=0)
print(b)
print("The session with the highest total. :  ", np.where(b==np.max(b)))

print("The complete workout records of members whose total calorie expenditure exceeded  1200 : " )
for i in range(0,5):
    if a[i]>1200:
        print(c[i])

print("The workout session in which the highest individual calorie expenditure was recorded, along with the corresponding member index : ", np.where(c==np.max(c)))

