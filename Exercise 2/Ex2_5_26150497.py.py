'''Write a program using the match-case statement that reads an integer from 1 to 12 and prints the corresponding 
month name. If the input is outside this range, print “Invalid month”.'''

i=int(input("Enter"))
match(i):
    case 1:
        print("January")
    case 2:
        print("Februay")
    case 3:
        print("March")
    case 4:
        print("April")
    case 5:
        print("May")
    case 6:
        print("June")
    case 7:
        print("July")
    case 8:
        print("August")
    case 9:
        print("September")
    case 10:
        print("October")
    case 11:
        print("November")
    case 12:
        print("December")
    case _:
        print("Enter a valid value")
