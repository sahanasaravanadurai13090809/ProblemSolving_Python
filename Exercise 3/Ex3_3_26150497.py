'''Write a function book_ticket(name, num_tickets, price_per_ticket=250) that calculates the total cost 
of movie tickets booked, where the price per ticket has a default value of ₹250. The function should 
return the customer's name and the total amount payable. Call the function using keyword arguments, 
in an order different from the function definition, once using the default price and once with a 
different price specified'''

def book_ticket(name, num_tickets, price_per_ticket=250):
    return name,price_per_ticket*num_tickets
a=input("Enter name")
a1=int(input("Number of tickets purchased"))
c=book_ticket(a, a1)
d=book_ticket(a, a1, 300)
print ("Name : " , c[0])
print ("Total price  : " , c[1])
print ("Name : " , d[0])
print ("Total price  : " , d[1])
