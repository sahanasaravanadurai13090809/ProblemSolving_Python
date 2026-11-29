'''A text file named reviews.txt contains customer reviews, one review per line. For example:
The product is excellent and easy to use.
The quality is poor and disappointing.
The delivery was fast and the service was good.
The product is bad and expensive.
The product is average.
Use the following positive keywords: excellent, good, great, fast, easy, happy. Use the following 
negative keywords: bad, poor, slow, expensive, disappointing, worst.
Write a Python program to read the file line by line and classify each review as Positive, Negative, or Neutral. Count positive and negative keywords without considering case.
Classify a review as Positive when the positive count is greater, Negative when the negative count is greater, and 
Neutral when the counts are equal. Display each review with its classification, count the number of reviews in each category, and write the results to sentiment_report.txt.'''

positive = ["excellent", "good", "great", "fast", "easy", "happy"]
negative = ["bad", "poor", "slow", "expensive", "disappointing", "worst"]
p = 0
n = 0
ne = 0
f = open("reviews.txt", "r")
s = f.read()
f.close()
f1 = open("sentiment_report.txt", "w")
s = s.lower().split("\n")
for i in s:
    pc = 0
    nc = 0
    for j in i.split():
        if j in positive:
            pc = pc + 1
        if j in negative:
            nc = nc + 1
    if pc > nc:
        result = "Positive"
        p = p + 1
    elif nc > pc:
        result = "Negative"
        n = n + 1
    else:
        result = "Neutral"
        ne = ne + 1
    print(i, "-", result)
    f1.write(i + " - " + result)
print("Positive reviews:", p)
print("Negative reviews:", n)
print("Neutral reviews:", ne) 
f1.write("\nPositive reviews: " + str(p))
f1.write("Negative reviews: " + str(n))
f1.write("Neutral reviews: " + str(ne))
f1.close() 
