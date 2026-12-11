#SI, Period 1, Testing phase ATM
# THE OCARINA OF SHADOWS - text adventure game (WORK IN PROGRESS)
# TODO: finish death_mountain(), gerudo_valley() rooms (they're stubs right now)
# TODO: add more enemies / balance combat
# TODO: polish intro text and add replay loop after win/lose

import random

# ================= VARIABLES =================
hearts = 10
maxHearts = 10
strength = 1
courage = 1
inventory = []
spiritualStones = 0
currentRoom = "Kokiri Forest"
gameOver = False

# flags (so items/fights don't reset)
gotWoodenSword = False
gotSmallKey = False
gotRedPotion = False
gotHeartContainer = False
gotStoneMountain = False
gotStoneGerudo = False
doorUnlocked = False
gotMasterSword = False
stalfosDefeated = False
ganonDefeated = False

# room connections
rooms = {
    "Kokiri Forest": ["Hyrule Field"],
    "Hyrule Field": ["Kokiri Forest", "Kakariko Village", "Death Mountain Trail",
                     "Zora's River", "Gerudo Valley", "Temple of Time"],
    "Kakariko Village": ["Hyrule Field", "Forest Temple"],
    "Forest Temple": ["Kakariko Village"],
    "Death Mountain Trail": ["Hyrule Field"],
    "Zora's River": ["Hyrule Field"],
    "Gerudo Valley": ["Hyrule Field"],
    "Temple of Time": ["Hyrule Field", "Ganon's Tower"],
    "Ganon's Tower": ["Temple of Time"],
}

# ================= FUNCTIONS =================

def showStats():
    print(f"Hearts: {hearts}/{maxHearts}")
    print(f"Strength: {strength}")
    print(f"Courage: {courage}")

def showInventory():
    if len(inventory) == 0:
        print("Your inventory is empty.")
    else:
        for item in inventory:
            print("- " + item)

def movePlayer(newRoom):
    global currentRoom
    match = next((r for r in rooms if r.lower() == newRoom.lower()), None)
    if match is not None and match in rooms[currentRoom]:
        currentRoom = match
    else:
        print("You can't go that way.")

def usePotion():
    global hearts
    if "Red Potion" in inventory:
        hearts = min(hearts + 5, maxHearts)
        inventory.remove("Red Potion")
        print("You drink the potion and feel better.")
    else:
        print("You don't have a potion.")

def trainStrength():
    global strength
    if currentRoom == "Kokiri Forest":
        strength += 1
        print(f"You train with the sword master. Strength is now {strength}.")
    else:
        print("There is no one here to train you.")

def playOcarina():
    global courage
    if currentRoom == "Temple of Time":
        courage += 1
        print(f"Your song echoes through the temple. Courage is now {courage}.")
    else:
        print("You play the ocarina, but nothing happens here.")

def combat(enemyName):
    global hearts, gameOver, spiritualStones, stalfosDefeated, ganonDefeated
    if enemyName == "Stalfos":
        enemyHP, enemyDamage = 15, 3
    else:
        enemyHP, enemyDamage = 30, 5
    print(f"A {enemyName} appears! It has {enemyHP} HP.")

    while hearts > 0 and enemyHP > 0:
        dodged = False
        print("1. Attack   2. Dodge   3. Use Item")
        choice = input("Choose: ")

        if choice == "1":
            dmg = strength * 2 if gotMasterSword else strength
            enemyHP -= dmg
            print(f"You hit the {enemyName} for {dmg} damage!")
        elif choice == "2":
            roll = random.randint(1, 10)
            if roll <= courage:
                dodged = True
                print("You dodged the attack!")
            else:
                print("You stumble and fail to dodge.")
        elif choice == "3":
            usePotion()
        else:
            print("That's not a valid choice.")
            continue

        if enemyHP > 0:
            if dodged:
                print(f"The {enemyName} misses you.")
            else:
                hearts -= enemyDamage
                print(f"The {enemyName} hits you for {enemyDamage}! Hearts left: {hearts}")

    if enemyHP <= 0:
        if enemyName == "Stalfos":
            stalfosDefeated = True
            spiritualStones += 1
            print("The Stalfos falls! You got a Spiritual Stone.")
        else:
            ganonDefeated = True
            print("Ganondorf is defeated! Hyrule is saved!")
    else:
        print("You have fallen... Game Over.")
        gameOver = True

# ================= ROOMS =================

def kokiriForest():
    global gotWoodenSword
    print()
    print("You are in Kokiri Forest. The Great Deku Tree watches over you.")
    if not gotWoodenSword:
        take = input("There is a wooden sword here. Take it? (yes/no): ").lower()
        if take == "yes":
            gotWoodenSword = True
            inventory.append("Wooden Sword")
            print("You picked up the Wooden Sword.")

def hyruleField():
    print()
    print("You stand in the middle of Hyrule Field. Paths lead in every direction.")

def kakarikoVillage():
    global gotSmallKey, gotRedPotion
    print()
    print("You are in Kakariko Village. A path leads up to the Forest Temple.")
    if not gotSmallKey:
        take = input("You spot a small key on a table. Take it? (yes/no): ").lower()
        if take == "yes":
            gotSmallKey = True
            inventory.append("Small Key")
            print("You picked up the Small Key.")
    if not gotRedPotion:
        take = input("A red potion sits by the door. Take it? (yes/no): ").lower()
        if take == "yes":
            gotRedPotion = True
            inventory.append("Red Potion")
            print("You picked up the Red Potion.")

def forestTemple():
    global doorUnlocked
    print()
    print("You are at the Forest Temple.")
    if not doorUnlocked:
        if "Small Key" in inventory:
            doorUnlocked = True
            inventory.remove("Small Key")
            print("You use the Small Key. The door creaks open.")
        else:
            print("The door is locked. You need a Small Key.")
            return
    if not stalfosDefeated:
        print("A Stalfos blocks your path!")
        fight = input("Fight it? (yes/no): ").lower()
        if fight == "yes":
            combat("Stalfos")
    else:
        print("The temple is quiet. The Stalfos is already defeated.")

def deathMountain():
    global gotStoneMountain, spiritualStones
    print()
    print("You climb Death Mountain Trail. TODO: add Dodongo enemy fight here")
    if not gotStoneMountain:
        take = input("A glowing stone sits in the rocks. Take it? (yes/no): ").lower()
        if take == "yes":
            gotStoneMountain = True
            spiritualStones += 1
            print("You got a Spiritual Stone!")

def zorasRiver():
    global gotHeartContainer
    print()
    print("You are at Zora's River. The water rushes past.")
    if not gotHeartContainer:
        take = input("You see a Heart Container on the bank. Take it? (yes/no): ").lower()
        if take == "yes":
            gotHeartContainer = True
            eatHeartContainer()

def gerudoValley():
    global gotStoneGerudo, spiritualStones
    print()
    print("You arrive at Gerudo Valley. TODO: finish this room, add Gerudo guards")
    if not gotStoneGerudo:
        take = input("A spiritual stone glints in the sand. Take it? (yes/no): ").lower()
        if take == "yes":
            gotStoneGerudo = True
            spiritualStones += 1
            print("You got a Spiritual Stone!")

def eatHeartContainer():
    global maxHearts, hearts
    maxHearts += 2
    hearts = maxHearts
    print("Your heart gauge grows! Hearts are now full.")

def templeOfTime():
    global gotMasterSword
    print()
    print("You are at the Temple of Time. The Master Sword rests in its pedestal.")
    play = input("Play the ocarina here? (yes/no): ").lower()
    if play == "yes":
        playOcarina()
    if spiritualStones >= 3:
        if not gotMasterSword:
            gotMasterSword = True
            inventory.append("Master Sword")
            print("You pull the Master Sword from the pedestal!")
    else:
        print(f"The sword won't budge. You need 3 Spiritual Stones (you have {spiritualStones}).")

def ganonsTower():
    print()
    if gotMasterSword:
        print("Ganondorf waits at the top of his tower.")
        if not ganonDefeated:
            fight = input("Face him? (yes/no): ").lower()
            if fight == "yes":
                combat("Ganondorf")
    else:
        print("A dark force pushes you back. You need the Master Sword.")

def runCurrentRoom():
    if currentRoom == "Kokiri Forest":
        kokiriForest()
    elif currentRoom == "Hyrule Field":
        hyruleField()
    elif currentRoom == "Kakariko Village":
        kakarikoVillage()
    elif currentRoom == "Forest Temple":
        forestTemple()
    elif currentRoom == "Death Mountain Trail":
        deathMountain()
    elif currentRoom == "Zora's River":
        zorasRiver()
    elif currentRoom == "Gerudo Valley":
        gerudoValley()
    elif currentRoom == "Temple of Time":
        templeOfTime()
    elif currentRoom == "Ganon's Tower":
        ganonsTower()

def restartGame():
    # TODO: call this when the player wants to replay after winning/losing
    pass

# ================= MAIN PROGRAM =================

print("THE OCARINA OF SHADOWS")
print("Ganondorf has cursed the Sacred Realm. Collect the 3 Spiritual Stones,")
print("pull the Master Sword, and save Hyrule.")
print("Type 'help' to see commands.")

while not gameOver:
    runCurrentRoom()
    if gameOver:
        break
    if ganonDefeated:
        print("You saved Hyrule! You win!")
        break

    print()
    print("Exits: " + ", ".join(rooms[currentRoom]))
    cmd = input("> ").lower()

    if cmd == "stats":
        showStats()
    elif cmd == "inventory":
        showInventory()
    elif cmd == "train":
        trainStrength()
    elif cmd == "ocarina":
        playOcarina()
    elif cmd == "potion":
        usePotion()
    elif cmd.startswith("go "):
        movePlayer(cmd[3:])
    elif cmd == "quit":
        print("Thanks for playing!")
        break
    elif cmd == "help":
        print("Commands: go <room>, stats, inventory, train, ocarina, potion, quit")
    else:
        print("I don't understand that. Type 'help'.")

# TODO: ask player if they want to play again and call restartGame()
print("Game ended.") 