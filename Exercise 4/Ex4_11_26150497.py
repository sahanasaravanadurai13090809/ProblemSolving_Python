'''Write a Python program for a discussion forum that replaces a specified inappropriate word with *** Input: This is a bad message Word to replace: bad Output: This is a *** message. Do not use the built-in replace() method. '''

message = input("Enter the message: ")
word = input("Word to replace: ")

words = message.split()
result = []

for w in words:
    if w == word:
        result.append("*")
    else:
        result.append(w)

print(" ".join(result))
