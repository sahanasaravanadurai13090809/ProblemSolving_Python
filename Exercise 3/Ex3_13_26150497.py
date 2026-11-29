'''A customer feedback app collects star ratings (1 to 5) from multiple customers for a product. The 
product manager wants to quickly find out how many customers gave a specific rating. Write a 
function count_occurrences(target_rating, *ratings) that returns the number of times target_rating 
appears among the given ratings, using a loop over the arguments (no lists, tuples, or dictionaries).'''

def count_occurrences(target_rating, *ratings):
    s=0
    for i in ratings :
        if(i==target_rating):
            s=s+1
    return s

a=eval(input("Enter"))
b=int(input("Enter the target rating"))
print(b," appears " , count_occurrences(b,*a) , " times")
