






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
        print("3. Use Healing Potion")
        print("4. Save Game")
        print("5. Quit Game")

        choice = int(input("Choice: "))
        if choice == 1:
            print("You chose to go further...")
        elif choice == 2:
            print("You open your backpack.")
        elif choice == 3:
            print("You used a healing potion")
        elif choice == 4:
            print("You saved your game")
        elif choice == 5:
            print("You arent quite ready traveller, goodbye.")
            break
        else:
            print("Invalid choice, Please try again.")



def start_menu():
    print("===== DUNGEON CRAWLER =====")
    print("1. New Game")
    print("2. Load Game")
    print("3. Exit")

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

    if name != "exit":   
        health = 100
        gold = 0
        rooms_explored = 0
        inventory = []

        main_menu(name, health, gold, rooms_explored, inventory)











if __name__ == "__main__":
    main()