section = input("Enter class section name: ")
coordinator = input("Enter sports coordinator name: ")

sports = ["Basketball", "Volleyball", "Badminton", "Table Tennis", "Soccer"]

print("\nAvailable Sports Events:")
for i in range(len(sports)):
    print(f"{i+1}. {sports[i]}")

games = []
total_points = 0

for i in range(4):
    print(f"\nGame Entry {i+1}")
    sport_num = int(input("Enter sport number (1-5) or 0 to skip: "))

    if sport_num == 0:
        continue

    if 1 <= sport_num <= 5:
        opponent = input("Enter opposing section name: ")
        result = input("Enter result (W/L): ").upper()
        if result == "W":
            points = 3
        elif result == "L":
            points = 0
        else:
            print("Invalid result. Skipping entry.")
            continue

        total_points += points

        games.append({
            "sport": sports[sport_num - 1],
            "category": "Team Sport",
            "opponent": opponent,
            "result": result,
            "points": points
        })
    else:
        print("Invalid sport number. Skipping entry.")

if total_points >= 9:
    standing = "GOLD CONTENDER"
elif total_points >= 6:
    standing = "SILVER PUSH"
else:
    standing = "KEEP FIGHTING!"
print("\n===== GAME RESULTS BOARD =====")
print(f"Section: {section}")
print(f"Coordinator: {coordinator}\n")
for idx, game in enumerate(games, start=1):
    print(f"Game {idx}:")
    print(f"  Sport: {game['sport']}")
    print(f"  Category: {game['category']}")
    print(f"  Opponent: {game['opponent']}")
    print(f"  Result: {game['result']}")
    print(f"  Points Earned: {game['points']}\n")
print(f"Total Points: {total_points}")
print(f"Section Standing: {standing}")
