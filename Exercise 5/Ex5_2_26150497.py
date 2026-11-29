'''A supermarket scanner records the product ID every time an item is scanned. Sometimes the same 
product is scanned more than once. Consider the following list:
products = [101, 102, 103, 101, 104, 102, 105, 101]
Write a Python program to create a new list containing only the product IDs that occur more than 
once. Each repeated product ID should appear only once in the new list'''


a = [101, 102, 103, 101, 104, 102, 105, 101]
b = []
c= []
for i in a:
    if i in b:
        if i not in c:
            c.append(i)
    else:
        b.append(i)
print("Repeated product IDs:", c)
