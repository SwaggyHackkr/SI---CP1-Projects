#SI, Dictionary notes

# Collection of key and value pairs

car = {
    "make": "jeep",
    "model": "wrangle",
    "color": "silver",
    "year": 2023
}
keys = list(car.keys())
values = list(car.values())
for key in keys:
    print(f"{key} is {car[key]}")

print(values)
print(len(car))
if "transmission" in car:
    print(car {"transmission"})
else:
    car["transmission"] = "automatic"


car.pop("color")
keys = list(car.keys())
for key in keys:
    print(f"{key} is {car{keys}}")

avatar = {
    "water":{
        "katara": "Water bender",
        "Sokka": "Leader",
    },
    "Earth":{
        "Toph": "Earth bender, The GOAT!",
        "Suki": "Warrior from Kyoshi Island",

    },
    "Air":{
        "Aang": "Air bender, the Avatar.",

    },
    "Fire":{
        "Zuko": "Fire bender, future fire lord.",
        "Iroh": "The actual GOAT. Fire bender, Dragon of the West",
        "Azula": "Fire lord for 1 hour. Amazing fire bender",
    }
}

print(avatar["Fire"]["Iroh"])



import turtle as t

import random

t.showturtle

maze_1 = t.Turtle()
maze_1.penup()
maze_1.pendown()
maze_1.foward(500)
maze_1.backward(500)