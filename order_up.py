#SI, Period 1, Order up assignment

# Pseudocode:
# 1. Store the menu items and prices in dictionaries
# 2. Ask the user for a drink, a main course, and 2 sides
#    (keep asking if they type something not on the menu)
# 3. Add up the total cost
# 4. Print out their full order and the total

drinks = {
    "coke": 1.99,
    "sprite": 1.99,
    "iced tea": 2.49,
    "lemonade": 2.49,
}

mains = {
    "burger": 3.99,
    "cheeseburger": 4.99,
    "chicken sandwich": 6.99,
    "pasta": 9.99,
}

sides = {
    "fries": 3.99,
    "salad": 4.99,
    "onion rings": 4.49,
    "mozzarella sticks": 5.49,
}

print("Welcome to the Pedros diner!")


while True:
    drink = input("Choose a drink: ").lower()
    if drink in drinks:
        break
    print("Sorry, that's not on the menu. Try again.")


while True:
    main = input("Choose a main course: ").lower()
    if main in mains:
        break
    print("Sorry, that's not on the menu. Try again.")


side1 = ""
side2 = ""
while True:
    side1 = input("Choose side dish #1: ").lower()
    if side1 not in sides:
        print("Sorry, that's not on the menu. Try again.")
    else:
        break

while True:
    side2 = input("Choose side dish #2: ").lower()
    if side2 not in sides:
        print("Sorry, that's not on the menu. Try again.")
    elif side2 == side1:
        print("You already picked that one, pick a different side.")
    else:
        break

total = drinks[drink] + mains[main] + sides[side1] + sides[side2]

print()
print("Your order:")
print("Drink:", drink.capitalize())
print("Main Course:", main.title())
print("Side Dishes:")
print(side1.capitalize())
print(side2.capitalize())
print("Total Cost: $" + str(round(total, 2)))