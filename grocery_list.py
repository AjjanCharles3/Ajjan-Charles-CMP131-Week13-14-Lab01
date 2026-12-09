# Student Name: Charles Ajjan
# Course: CMP 131
# Weeks: 13 and 14
# Lab: 1
# Assignment: Grocery List Manager
# Date: 12-8-26


# Display the main menu options
def display_menu():
    print("\n--- GROCERY LIST MENU ---")
    print("1. Add an item")
    print("2. View grocery list")
    print("3. Remove an item")
    print("4. Exit")
# Add a valid, non-empty item to the grocery list
def add_item(grocery_list):
    item = input("Enter the grocery item to add: ").strip()
    if item == "":
        print("Error: Item cannot be empty.")
    else:
        grocery_list.append(item)
        print(f"'{item}' has been added to your grocery list.")
# Display all items in the grocery list numbered starting at 1
def view_items(grocery_list):
    print("\n--- YOUR GROCERY LIST ---")
    if not grocery_list:
        print("Your grocery list is currently empty.")
    else:
        for index in range(len(grocery_list)):
            print(f"{index + 1}. {grocery_list[index]}")
# Remove an item by its displayed number with full input validation
def remove_item(grocery_list):
    if not grocery_list:
        print("\nYour grocery list is empty. Nothing to remove.")
        return
    view_items(grocery_list)
    choice = input("\nEnter the number of the item to remove: ").strip()
    if not choice.isdigit():
        print("Error: Please enter a valid number.")
        return
    item_number = int(choice)
    if 1 <= item_number <= len(grocery_list):
        removed_item = grocery_list.pop(item_number - 1)
        print(f"'{removed_item}' has been removed from your grocery list.")
    else:
        print(f"Error: Please enter a number between 1 and {len(grocery_list)}.")
# Main function controlling the program loop and menu selection
def main():
    grocery_list = []
    while True:
        display_menu()
        menu_choice = input("Select an option (1-4): ").strip()

        if menu_choice == "1":
            add_item(grocery_list)
        elif menu_choice == "2":
            view_items(grocery_list)
        elif menu_choice == "3":
            remove_item(grocery_list)
        elif menu_choice == "4":
            print("\nExiting Grocery List Manager. Goodbye!")
            break
        else:
            print("Invalid option. Please choose a number from 1 to 4.")
# Call the main function to start the program
main()
