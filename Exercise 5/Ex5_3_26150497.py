def display(numbers):
    print("List:", numbers)


def smallest(numbers):
    smallest = numbers[0]
    for i in range(1, 10):
        if numbers[i] < smallest:
            smallest = numbers[i]
    print("Smallest element:", smallest)


def largest(numbers):
    largest = numbers[0]
    for i in range(1, 10):
        if numbers[i] > largest:
            largest = numbers[i]
    print("Largest element:", largest)


def search(numbers, element):
    found = False
    for i in range(10):
        if numbers[i] == element:
            print("Element found at position:", i + 1)
            found = True
    if found == False:
        print("Element not found in the list.")


numbers = []
for i in range(10):
    num = int(input("Enter integer: "))
    numbers.append(num)

display(numbers)
smallest(numbers)
largest(numbers)

element = int(input("Enter element to search: "))
search(numbers, element)
