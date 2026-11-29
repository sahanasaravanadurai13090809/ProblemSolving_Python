'''A text file named environment.txt contains environmental reports, one report per line. For example:
Heavy rainfall caused flooding in the city.
Air pollution levels increased near the industrial area.
The lake water quality improved after cleanup.
Plastic waste was found along the beach.
Tree planting reduced heat near the school.
Use the following keyword categories:
Water Issues: rainfall, flooding, lake, water
Air Issues: air, pollution, smoke
Waste Issues: plastic, waste, garbage
Positive Environmental Action: improved, cleanup, planting, reduced
Write a Python program to read the reports line by line and classify each report by matching 
keywords without considering case. Display each report and its category, and count the number of 
reports in each category. A report may belong to more than one category if it contains keywords 
from multiple categories. Write all reports classified under Water Issues, Air Issues, or Waste 
Issues to environment_alerts.txt.'''


water = ["rainfall", "flooding", "lake", "water"]
air = ["air", "pollution", "smoke"]
waste = ["plastic", "waste", "garbage"]
positive = ["improved", "cleanup", "planting", "reduced"]
w = 0
a = 0
wa = 0
p = 0
f = open("environment.txt", "r")
s = f.read()
f.close()
s = s.lower().split("\n")
f1 = open("environment_alerts.txt", "w")
for i in s:
    category = []
    for j in i.split():
        if j in water and "Water Issues" not in category:
            category.append("Water Issues")
            w = w + 1
        if j in air and "Air Issues" not in category:
            category.append("Air Issues")
            a = a + 1
        if j in waste and "Waste Issues" not in category:
            category.append("Waste Issues")
            wa = wa + 1
        if j in positive and "Positive Environmental Action" not in category:
            category.append("Positive Environmental Action")
            p = p + 1
    if len(category) == 0:
        category.append("No Category")
    print(i, "-", ", ".join(category))
    if "Water Issues" in category or "Air Issues" in category or "Waste Issues" in category:
        f1.write(i + " - " + ", ".join(category) + "\n")
print("Water Issues:", w)
print("Air Issues:", a)
print("Waste Issues:", wa)
print("Positive Environmental Action:", p)
f1.close()
