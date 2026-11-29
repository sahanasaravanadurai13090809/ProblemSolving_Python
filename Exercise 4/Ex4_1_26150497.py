MyString = "Data Science 2026"
print(MyString[0:4])  #Displays the first 4 letters
print(MyString[len(MyString)-1]) #MyString[16]=6
print(MyString[-6:-1]) #Displays the letters from -6 to -2
print(2 * MyString) #Displays the string twice
print(MyString[::-2]) #Displays the letters from back skipping 1 letter in b/w 
print(MyString[:4] + MyString[4:]) # letters from 0 to 3 + all letters from 4
print(MyString.swapcase()) #Toggles the case
print(MyString.startswith("Data")) #Checks if the string starts with the word 'Data'
print(MyString.endswith("2026"))#Checks if the string ends with the word '2026'
print(MyString.upper()) # Turns everything into uppercase
print(MyString.lower())# Turns everything into lowercase
print(MyString.count("a")) # Counts the no. of 'a'
print(MyString.find("Science")) # finds the starting index of "Science" in the string
print(MyString.index("Data")) # finds the starting index of "Data" in the string
print(MyString.replace("Science", "Analytics")) # Replaces science with analytics
print(MyString.split(" ")) # returns a tuple of all the words present in the string
print(MyString.isalpha()) # Checks if the string contains only alphabets 
print("2026".isdigit())# Checks if the string contains only numbers
print("Data2026".isalnum()) #Checks if the string contains only numbers and alphabets
