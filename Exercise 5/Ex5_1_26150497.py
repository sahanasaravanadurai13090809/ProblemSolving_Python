'''Write a Python program to generate a list containing numbers between 1 and 20 that are divisible 
by 2 or 3. Perform the following operations on the generated list:
a) Display the complete list.
b) Display the first and last elements.
c) Display the first three elements.
d) Ask the user to enter a number and check whether it is present in the list.
e) Ask the user to enter a number and display its position if it is present.
f) Add the number 18 to the list.
g) Insert the number 12 at the second position.
h) Find how many times 12 occurs in the list.
i) Remove one occurrence of 12 from the list.
j) Remove the last element and display the removed element.
k) Reverse the list.
l) Arrange the elements in ascending order.
m) Display the elements in descending order.
n) Find and display the smallest value.
o) Find and display the largest value.
p) Calculate and display the total of all the elements.
q) Calculate and display the average of the elements.
r) Display the total number of elements in the list'''


a=[]
k=0
su=0
for i in range(1,21):
    if i%2==0 or i%3==0 :
        a.append(i)
for i in a:
    print (i,end=" ")
print ("The first element is " , a[0])
print ("The last element is " , a[len(a)-1])
for i in range(0,3):
    print (a[i])
s=int(input("Enter a number"))
for i in range (0,len(a)):
    if a[i]==s:
        k=1
        c=i
if k==1:
    print("Found in the position" , c+1)
else:
     print("Not found")
a.append(18)
print(a)
a.insert(1,12)
print(a)
su=a.count(12)
print(su)
a.remove(12)
print(a)
sa=a.pop()
print(sa)
a.reverse()
print(a)
a.sort()
print(a)
a.sort(reverse=True)
print(a)
print("Mamimum value" , a[0])
print("Minimum value" , a[len(a)-1])
c=sum(a)
print("Sum : " , c)
print("Average : " , sum(a)/len(a))
print("Number of elements" , len(a))
