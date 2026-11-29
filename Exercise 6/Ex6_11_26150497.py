'''A weather station records daily weather measurements for different cities.
weather = {"Chennai": {"temperature": 34.5, "humidity": 70, "rainfall": 12.5},"Coimbatore": {"temperature": 31.0, "humidity": 65, "rainfall": 8.0},"Madurai": {"temperature": 36.2, "humidity": 60, "rainfall": 4.5},"Ooty": {"temperature": 22.5, "humidity": 80, "rainfall": 25.0} }
Write a Python program to perform the following operations:
1. Display weather details for all cities.
2. Add weather information for a new city.
3. Update the temperature, humidity, or rainfall for a city.
4. Display cities where the temperature exceeds 33°C.
5. Identify the city with the highest temperature.
6. Identify the city with the highest rainfall.
7. Calculate the average temperature across all cities.
8. Sort cities by temperature in ascending order.
9. Display cities with humidity above 70%.
10. Calculate the total recorded rainfall across all cities. '''

weather = {
    "Chennai": {"temperature": 34.5, "humidity": 70, "rainfall": 12.5},
    "Coimbatore": {"temperature": 31.0, "humidity": 65, "rainfall": 8.0},
    "Madurai": {"temperature": 36.2, "humidity": 60, "rainfall": 4.5},
    "Ooty": {"temperature": 22.5, "humidity": 80, "rainfall": 25.0}
}

print("Weather Details:")
for a, b in weather.items():
    print(a, b)

weather["Trichy"] = {
    "temperature": 33.0,
    "humidity": 75,
    "rainfall": 10.0
}
print("After Adding New City:")
print(weather["Trichy"])

weather["Chennai"]["temperature"] = 35.0
weather["Chennai"]["humidity"] = 72
weather["Chennai"]["rainfall"] = 15.0
print("After Updating Chennai:")
print(weather["Chennai"])

print("Cities with Temperature Above 33°C:")
for a, b in weather.items():
    if b["temperature"] > 33:
        print(a)

a = sorted(weather, key=lambda b: weather[b]["temperature"], reverse=True)
print("Highest Temperature:", a[0], weather[a[0]]["temperature"])

a = sorted(weather, key=lambda b: weather[b]["rainfall"], reverse=True)
print("Highest Rainfall:", a[0], weather[a[0]]["rainfall"])

a = 0
for b in weather.values():
    a += b["temperature"]

b = a / len(weather)
print("Average Temperature:",b)

print("Cities Sorted by Temperature:")
a = sorted(weather, key=lambda b: weather[b]["temperature"])
for b in a:
    print(b, weather[b]["temperature"])

print("Cities with Humidity Above 70%:")
for a, b in weather.items():
    if b["humidity"] > 70:
        print(a)

a = 0
for b in weather.values():
    a += b["rainfall"]

print("Total Rainfall:", a)
