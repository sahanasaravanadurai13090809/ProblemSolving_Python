'''Write a function calculate_bill(units, rate=8) to calculate an electricity bill. The function should 
compute the energy cost as units × rate. If the units consumed exceed 300, add an additional 10% 
surcharge on the energy cost (10% of units × rate). Then add a fixed meter maintenance charge of 
₹50 to get the final bill amount and return it. Call the function twice: using only the units (default rate 
of ₹8 applied) and using units and a different rate, with units above 300'''

def calculate_bill(units, rate=8):
    if(units>300):
        return (((10*units )/100)*rate)+50
    else:
        return (units*rate)+50
a=int(input("Enter units"))
print(calculate_bill(a,10))
print(calculate_bill(a))

























