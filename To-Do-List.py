print("===Selamat datang di Toko Buah Maju Jaya!====")

def sapa(nama):
    print("Halo, " + nama + "Selamat datang di Toko buah.")
sapa(input("Zennsky"))

buah = ["apple", "banana", "orange", "grape", "mango", "kiwi", "pineapple", "strawberry", "blueberry", "watermelon" ]

while True:
    print("\nMenu:")
    print("1. Add a fruit")
    print("2. Remove a fruit")
    print("3. View the list of fruits")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        new_fruit = input("Enter a fruit to add: ")
        buah.append(new_fruit)
        print(f"{new_fruit} has been added to the list.")
    elif choice == "2":
        remove_fruit = input("Enter a fruit to remove: ")
        if remove_fruit in buah:
            buah.remove(remove_fruit)
            print(f"{remove_fruit} has been removed from the list.")
        else:
            print(f"{remove_fruit} is not in the list.")
    elif choice == "3":
        print("Current list of fruits:")
        for i, fruit in enumerate(buah, start=1):
            print(f"{i}. {fruit}")
    elif choice == "4":
        print("===Goodluck!===")
        break
    else:
        print("Invalid choice. Please try again.")




