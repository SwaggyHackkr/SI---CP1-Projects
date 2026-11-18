# SI, Nesting Notes
#Outter loop and inner loop are what keeps the a loop going unless u break it


win = True
text = False

if win:
    if text:
        print("Hallalujah")
    else:
        print("Try loser core playlist")
else:
    print("Try winning core playlist")

names = ["Pedro", "Pedrito", "Compadre", "Taiwo"]

while True:
    for name in names:
        print("f{name} me")
    again = input("Do you need to see them again: ")
    if again.lower() == "yes":
        pass
    else:
        break