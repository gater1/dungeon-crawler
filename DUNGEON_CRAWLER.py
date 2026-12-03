import random
import pickle


# Handles monster battles, attacking, and escaping.
def monster_encounter(health, gold):
    print("===== COMBAT =====")
    print()
    monster = random.randint(1, 3)
    if monster == 1:
        monster_name = "Zombie"
        monster_health = 20
        min_damage = 3
        max_damage = 8
        print("A Zombie emerges from the ground...")
    elif monster == 2:
        monster_name = "Skeleton"
        monster_health = 30
        min_damage = 5
        max_damage = 10
        print("A Skeleton in old armour appears!")
    else:
        monster_name = "Demon"
        monster_health = 40
        min_damage = 7
        max_damage = 12
        print("A Demon climbs out of hell...")

    print(f"\nYour Health: {health}")
    print(f"{monster_name} Health: {monster_health}")

    while monster_health > 0 and health > 0:
        print("1. Attack")
        print("2. Flee")
        try:
            choice = int(input("\nEnter choice: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 1:
            player_damage = random.randint(8, 15)
            monster_health = max(monster_health - player_damage, 0)
            print(f"\nYou dealt {player_damage} damage!")
            print(f"{monster_name} Health: {monster_health}")

            if monster_health <= 0:
                print(f"You defeated the {monster_name}!")
                gold += 10
                print("You earned 10 gold!")
            elif monster_health > 0:
                monster_damage = random.randint(min_damage, max_damage)
                health = max(health - monster_damage, 0)
                print(f"\n{monster_name} dealt {monster_damage} damage!")
                print(f"Your Health: {health}")

        elif choice == 2:
            escape = random.randint(1, 2)

            if escape == 1:
                print("You successfully fled the battle!")
                break
            else:
                print("You didn't get away!")
                monster_damage = random.randint(min_damage, max_damage)
                health = max(health - monster_damage, 0)
                print(f"{monster_name} dealt {monster_damage} damage!")
                print(f"Your Health: {health}")
        else:
            print("Invalid number, try again.")

    return health, gold


# Handles room exploration, monster gold and health potion rates.
def explore_room(rooms_explored, health, gold, inventory):
    rooms_explored += 1
    number = random.randint(1, 10)

    if number >= 1 and number <= 4:
        health, gold = monster_encounter(health, gold)
    elif number >= 5 and number <= 7:
        print("\nYou find a Chest!")
        gold_amount = random.randint(10, 30)
        print(f"There was {gold_amount} gold inside!")
        gold += gold_amount
        print(f"You have {gold} gold.\n")
    elif number >= 8 and number <= 9:
        print("\nYou find a Health Potion!")
        inventory.append("Health Potion")
        print("The potion has been added to your inventory.\n")
    else:
        print("You enter a dark, empty room.")

    return rooms_explored, health, gold, inventory

# Handles consuming health potions.
def use_health_potion(health, inventory):
    if "Health Potion" in inventory:
        healing_amount = 25
        health = min(health + healing_amount, 100)
        inventory.remove("Health Potion")
        print(f"Your health is now {health}")
    else:
        print("You don't have any Health Potions.")

    return health, inventory



# Displays player inventory and total items.
def view_inventory(inventory):
    print("\n===== INVENTORY =====")
    if len(inventory) == 0:
        print("Your inventory is empty.")
    else:
        for i, item in enumerate(inventory, start=1):
            print(f"{i}. {item}")

    total = len(inventory)
    print(f"Total items: {total}")
    print()

# Saves game
def save_game(name, health, gold, rooms_explored, inventory):
    save_data = [name, health, gold, rooms_explored, inventory]
    with open("dungeon_save.dat", "wb") as file:
        pickle.dump(save_data, file)
    print("Game saved successfully")


# Loads Game
def load_game():
    try:
        with open("dungeon_save.dat", "rb") as file:
            save_data = pickle.load(file)
    except FileNotFoundError:
        print("No saved game found!")
        return None
    
    name, health, gold, rooms_explored, inventory = save_data
    return name, health, gold, rooms_explored, inventory

# Displays main menu, player stats, command options, and handles winning/losing conditions
def main_menu(name, health, gold, rooms_explored, inventory):
    while True:
        print("===== MAIN MENU =====")
        print(f"Player: {name}")
        print(f"Health: {health}")
        print(f"Gold: {gold}")
        print(f"Rooms Explored: {rooms_explored} / 10")
        print()
        print("1. Explore Next Room")
        print("2. View Inventory")
        print("3. Use Health Potion")
        print("4. Save Game")
        print("5. Quit Game")
        print()

        try:
            choice = int(input("Choice: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 1:
            rooms_explored, health, gold, inventory = explore_room(rooms_explored, health, gold, inventory)
            if health <= 0:
                print("\n===== GAME OVER =====")
                print(f"{name}, you have been defeated!")
                print(f"Rooms explored: {rooms_explored}")
                print(f"Total Gold: {gold}")
                print("Better luck next time!")
                break
            elif rooms_explored == 10:
                print("\n===== CONGRATULATIONS! =====")
                print(f"{name} has escaped the dungeon!")
                print(f"Rooms Explored: {rooms_explored}")
                print(f"Remaining Health: {health}")
                print(f"Total Gold: {gold}")
                print("You Win!")
                break
        elif choice == 2:
            view_inventory(inventory)
        elif choice == 3:
            health, inventory = use_health_potion(health, inventory)
        elif choice == 4:
            save_game(name, health, gold, rooms_explored, inventory)
        elif choice == 5:
            print(f"You aren't quite ready {name}, Goodbye.")
            break
        else:
            print("Invalid choice, Please try again.")


# Displays start menu + command options
def start_menu():
    print("===== DUNGEON CRAWLER =====")
    print("1. New Game")
    print("2. Load Game")
    print("3. Exit")
    print()

    while True:
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number.")
            continue
        if choice == 1:
            name = input("\nEnter your name: ")
            print(f"Welcome to Dungeon Crawler, {name}!")
            print("You must survive 10 rooms to escape!")
            print()
            return name, 100, 0, 0, []
        elif choice == 2:
            save_data = load_game()
            if save_data == None:
                continue
            name, health, gold, rooms_explored, inventory = save_data
            return name, health, gold, rooms_explored, inventory
        elif choice == 3:
            print("Goodbye traveller, come back when you aren't afraid...")
            return None
        else:
            print("Invalid Number.")


# Runs the game and returns to the starting menu after each game.
def main():
    while True:
        game_data = start_menu()

        if game_data == None:
            break

        name, health, gold, rooms_explored, inventory = game_data

        main_menu(name, health, gold, rooms_explored, inventory)

# Starts the game.
if __name__ == "__main__":
    main()