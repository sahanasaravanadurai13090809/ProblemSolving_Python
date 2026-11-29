'''Write a function that accepts a tuple of numbers and creates two separate tuples: one containing the 
elements at even positions and another containing the elements at odd positions. Return both tuples 
as a nested tuple.
Sample Input:
(10, 20, 30, 40, 50, 60, 70)
Expected Output:
((10, 30, 50, 70), (20, 40, 60))'''

def accept():
    return eval(input("Enter a tuple of numbers: "))

def odd_even(a):
    even_list = []
    odd_list = []
    
    for i in range(0, len(a)):
        if i % 2 == 0:
            even_list.append(a[i])
        else:
            odd_list.append(a[i])
            

    return (tuple(odd_list), tuple(even_list))

user_tuple = accept()
tot = odd_even(user_tuple)
print("Result:", tot)

