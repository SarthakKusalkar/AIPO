
rooms = {}

for r in ["A", "B"]:
    rooms[r] = input("Enter status of room " + r + ": ").capitalize()

pos = input("Enter starting position (A/B): ").upper()
moves = 0

while "Dirty" in rooms.values():
    print("\nPosition:", pos)
    print("Rooms:", rooms)

    if rooms[pos] == "Dirty":
        print("Action: Suck")
        rooms[pos] = "Clean"
    elif pos == "A":
        pos = "B"
        moves += 1
        print("Action: Move Right")
    else:
        pos = "A"
        moves += 1
        print("Action: Move Left")

print("\nFinal Rooms:", rooms)
print("Total Moves:", moves)
print("All rooms cleaned!")
