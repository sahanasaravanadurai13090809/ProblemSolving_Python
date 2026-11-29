'''
A customer support chatbot for an e-commerce website needs to check incoming user 
messages for certain keywords, so it can route the query to the right department. A user 
sends the message: "I want to check the refund status of my order". The chatbot needs to 
check whether the word "refund" appears in the message, and also verify whether two 
variables referring to the department name actually point to the same string object in 
memory. (Hint: use in and is operator)
'''

a=input("Enter")
if "refund" in a :
    print("Your refund status is checked")
a1=input("Enter")
a2=input("Enter")
if a1==a2:
    print("Same department")
