'''Write a Python program that reads a social media post and displays all hashtags present in it.
Input: Learning #Python and #AI at #SNUChennai
Output: #Python #AI #SNUChennai'''

a = input("Enter the social media post: ")

a1 = post.split()

for i in a1:
    if word.startswith("#"):
        print(word, end=" ")
