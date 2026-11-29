'''A city festival committee maintains information about different festivals using the following :
festivals = {"Pongal": {"activities": ["Kolam", "Folk Dance", "Cooking Contest"],
            "days": 3, "budget": 25000.0, "location": "Chennai"},
            "Music Festival": {"activities": ["Classical Music", "Light Music", "Dance"],
            "days": 2, "budget": 18000.0, "location": "Coimbatore"},
            "Food Festival": {"activities": ["Cooking Show", "Food Stalls", "Tasting Event"],
            "days": 4, "budget": 30000.0, "location": "Madurai"},
            "Book Festival": {"activities": ["Book Exhibition", "Author Talk", "Quiz"],
            "days": 2, "budget": 12000.0, "location": "Chennai"} }
            1. Display all festivals and their details.
            2. Add a new festival with its activities, duration, budget, and location.
            3. Update the budget and duration of an existing festival.
            4. Display festivals whose budget is below an amount entered by the user.
            5. Recommend festivals that have at least three activities and last no more than three days.
            6. Identify the festivals with the highest and lowest budgets.
            7. Sort festivals by budget in ascending order.
            8. Calculate the total budget of all festivals.
            9. Add a new activity to an existing festival.
            10. Display all festivals conducted in Chennai. '''


festivals = {
    "Pongal": {
        "activities": ["Kolam", "Folk Dance", "Cooking Contest"],
        "days": 3, "budget": 25000.0, "location": "Chennai"
    },
    "Music Festival": {
        "activities": ["Classical Music", "Light Music", "Dance"],
        "days": 2, "budget": 18000.0, "location": "Coimbatore"
    },
    "Food Festival": {
        "activities": ["Cooking Show", "Food Stalls", "Tasting Event"],
        "days": 4, "budget": 30000.0, "location": "Madurai"
    },
    "Book Festival": {
        "activities": ["Book Exhibition", "Author Talk", "Quiz"],
        "days": 2, "budget": 12000.0, "location": "Chennai"
    }
}

print("All Festival Details:")
for a, b in festivals.items():
    print(a, b)

festivals["Art Festival"] = {
    "activities": ["Painting", "Drawing", "Craft"],
    "days": 3,
    "budget": 20000.0,
    "location": "Trichy"
}
print("New Festival Added:")
print(festivals["Art Festival"])

festivals["Pongal"]["budget"] = 28000.0
festivals["Pongal"]["days"] = 4
print("Updated Pongal Details:")
print(festivals["Pongal"])

a = float(input("Enter budget amount: "))
print("Festivals Below the Given Budget:")
for b, c in festivals.items():
    if c["budget"] < a:
        print(b)

print("Recommended Festivals:")
for a, b in festivals.items():
    if len(b["activities"]) >= 3 and b["days"] <= 3:
        print(a)

a = sorted(festivals, key=lambda b: festivals[b]["budget"])
print("Lowest Budget Festival:", a[0], festivals[a[0]]["budget"])
print("Highest Budget Festival:", a[-1], festivals[a[-1]]["budget"])

print("Festivals Sorted by Budget:")
a = sorted(festivals, key=lambda b: festivals[b]["budget"])
for b in a:
    print(b, festivals[b]["budget"])

a = 0
for b in festivals.values():
    a += b["budget"]
print("Total Budget:", a)

festivals["Pongal"]["activities"].append("Rangoli Competition")
print("Updated Pongal Activities:")
print(festivals["Pongal"]["activities"])

print("Festivals Conducted in Chennai:")
for a, b in festivals.items():
    if b["location"] == "Chennai":
        print(a)
