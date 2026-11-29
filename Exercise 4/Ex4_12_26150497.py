'''Write a Python program to compress a string by replacing consecutive repeated characters with the 
character followed by the number of times it occurs. Input: aaabbccccd Output: a3b2c4d1. Do not 
use buit in functions'''

s = input("Enter a string: ")

result = ""
count = 1

for i in range(len(s)):
    if i + 1 < len(s) and s[i] == s[i + 1]:
        count += 1
    else:
        result += s[i] + str(count)
        count = 1

print(result)
