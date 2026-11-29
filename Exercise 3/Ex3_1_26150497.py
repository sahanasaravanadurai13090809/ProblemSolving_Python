'''Write a function convert_units(value, unit) that converts a distance value from kilometers to both 
miles and meters, returning both converted values'''

def  convert_units(value, unit):
    if unit=="mile":
        return value * 0.621371
    elif unit=="meter":
        return value * 1000
    else :
        print("Invalid input")
a=int(input("Enter distance value to be coverted"))
b=input("Enter unit to which it has to be converted")
print(convert_units(a,b))
