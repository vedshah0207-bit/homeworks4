number = int(input("Enter a number: "))

numbers = [value for value in range(1, number)]
odd_numbers = [value for value in numbers if value % 2 != 0]

print("Numbers under", number, ":", numbers)
print("Odd numbers under", number, ":", odd_numbers)

fruits = ["apple", "banana", "orange", "grape"]
capitalized_fruits = [fruit.capitalize() for fruit in fruits]

print("Fruits:", fruits)
print("Capitalized fruits:", capitalized_fruits)