import random

def monster_encounter(health, gold):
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
        print("A Skeleton with old armour appears!")
    else:
        monster_name = "Demon"
        monster_health = 40
        min_damage = 7
        max_damage = 12
        print("A Demon climbs out of hell...")


    print(f"Your Health: {health}")
    print(f"{monster_name} Health: {monster_health}")






def explore_room(rooms_explored, gold, inventory):
    rooms_explored += 1
    number = random.randint(1, 10)

    if number >= 1 and number <= 4:
        print("A Monster Appears...")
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

    return rooms_explored, gold, inventory


def use_health_potion(health, inventory):
    if "Health Potion" in inventory:
        healing_amount = 25
        health = min(health + healing_amount, 100)
        inventory.remove("Health Potion")
        print(f"Your health is now {health}")
    else:
        print("You don't have any Health Potions.")

    return health, inventory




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

        choice = int(input("Choice: "))
        if choice == 1:
            rooms_explored, gold, inventory = explore_room(rooms_explored, gold, inventory)
        elif choice == 2:
            view_inventory(inventory)
        elif choice == 3:
            health, inventory = use_health_potion(health, inventory)
        elif choice == 4:
            print("You saved your game.")
        elif choice == 5:
            print("You aren't quite ready traveller, Goodbye.")
            break
        else:
            print("Invalid choice, Please try again.")



def start_menu():
    print("===== DUNGEON CRAWLER =====")
    print("1. New Game")
    print("2. Load Game")
    print("3. Exit")
    print()

    while True:
        choice = int(input("Enter your choice: "))
        if choice == 1:
            name = input("\nEnter your name: ")
            print(f"Welcome to Dungeon Crawler, {name}!")
            print("You must survive 10 rooms to escape!")
            print()
            return name
        elif choice == 2:
            print("STILL WORKING ON LOADING FUNCTION")
            break
        elif choice == 3:
            print("Goodbye traveller, come back when you aren't afraid...")
            break
        else:
            print("Invalid Number.")



def main():
    name = start_menu()

    if name != None:   
        health = 100
        gold = 0
        rooms_explored = 0
        inventory = []

        main_menu(name, health, gold, rooms_explored, inventory)











if __name__ == "__main__":
    main()