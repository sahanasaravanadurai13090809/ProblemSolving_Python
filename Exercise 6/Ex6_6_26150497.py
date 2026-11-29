'''An online shopping website wants to identify frequently occurring words in customer reviews.
review = "good product good quality excellent product good quality"
a) Count the frequency of each word.
b) Treat uppercase and lowercase versions of a word as the same.
c) Display only the words occurring more than once. '''

a = "good product good quality excellent product good quality"
b = a.lower().split()
c = {}

for i in b:
    if i in c:
        c[i] += 1
    else:
        c[i] = 1
print("Word Frequencies:")
for k,v in c.items():
    print(k, ":", v)
print("Words occurring more than once:")
for k,v in c.items():
    if v > 1:
        print(k, ":", v)
