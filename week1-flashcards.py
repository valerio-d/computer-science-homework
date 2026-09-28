print(f"{'='*10} Welcome to the Console Flashcard App {'='*10}")

main_storage = {}

def input_formatter(user_input):
    user_input = user_input.strip().lower()
    return user_input


def next_item_looper():
    while True:
        next_item_question = input("create next flashcard? y/n: ")
        if input_formatter(next_item_question) == "y":
            return True

        elif input_formatter(next_item_question) == "n":
            return False

        else:
            print("Invalid input, enter either y or n")


def add_flashcard(setName):
    front = input("Insert card front: ")
    back = input("Insert card back: ")

    main_storage[setName][front] = back #THIS LINE IS IMPORTANT! add a new term to the dictionary without redefining it
    next_item = next_item_looper()
    return next_item


def create_set():
    setName = input("please input the name of the new set: ")
    main_storage[setName] = {}
    next_item = True

    while next_item == True:
        next_item = add_flashcard(setName)

    if next_item == False:
        print(f"Set {setName} successfully created, returning to menu...")
        menuStart()


def edit_set(choice, set_index=None):
    try:
        if set_index is None:
            print(main_storage[choice])
            set_index = int(input("which set item in the set would you like to edit? \nenter the flashcard number (starting from zero): "))

        selected_flashcard_key = list(main_storage[choice].keys())[set_index] #convert to list and find the key corresponding to the inputted index
        selected_flashcard_value = main_storage[choice][selected_flashcard_key]

    except IndexError:
        print("error, that item was not found")
        edit_set(choice)
        return

    print(f"front:\n {selected_flashcard_key},\n back:\n{selected_flashcard_value}")

    action = input("edit (F)ront or edit (B)ack: ")
    if input_formatter(action) == "f":
        new_front = input("Insert the new value of the front: ")
        main_storage[choice][new_front] = main_storage[choice].pop(selected_flashcard_key)
        print(f"Successfully updated flashcard front to: {new_front}")

        action = input("would you like to edit the back too? y/n: ")
        if input_formatter(action) == "y":
            new_back = input("Insert the new value of the back: ")
            main_storage[choice][new_front] = new_back
            print(f"Successfully updated flascard front to: {new_front} and back to: {new_back}")
            menuStart()

        else:
            menuStart()

    elif input_formatter(action) == "b":
        new_back = input("Insert the new value of the back: ")
        main_storage[choice][selected_flashcard_key] = new_back
        print(f"Successfully updated flascard back to: {new_back}")
        menuStart()

    else:
        edit_set(choice, set_index)


def review_set(choice):
    for key, value in main_storage[choice].items():
        print(f"=== {key} ===")

        pressed_key = input("press F to flip the card, press X to stop\n")
        if input_formatter(pressed_key) == 'f':
            print(f"=== {value} ===")
            print("=" * 8)

        elif input_formatter(pressed_key) == 'x':
            open_existing_set()
            return
    print("Set completed!")

    action = input("would you like to \n (R)eview or \n(E)dit this set \n(X) to go back \n: ")
    if input_formatter(action) == "r":
        review_set(choice)

    elif input_formatter(action) == "e":
        edit_set(choice)

    elif input_formatter(action) == "x":
        open_existing_set()

    else:
        print("invalid input, reverting...")
        open_existing_set()


def open_existing_set():
    print("=" * 16)
    print(main_storage)
    choice = input("which set would you like to access? (press X to go back) \n")
    if choice == "x":
        menuStart

    elif choice in main_storage:
        action = input("would you like to \n (R)eview or \n(E)dit this set \n(X) to go back \n: ")
        if input_formatter(action) == "r":
            review_set(choice)

        elif input_formatter(action) == "e":
            edit_set(choice)

        elif input_formatter(action) == "x":
            menuStart()

        else:
            print("invalid input, reverting...")
            open_existing_set()

    else:
        print("set doesn't exist, check spelling and try again")
        open_existing_set()


def menuStart():
    print("What would you like to do?")
    choice = input("(C)reate flashcard set \n (A)ccess existing sets: ")

    if input_formatter(choice) == "c":
        create_set()

    elif input_formatter(choice) == "a":
        if not main_storage:
            print("Error, no existing flashcard set found... \n creating new flashcard set...")
            create_set()

        else:
            open_existing_set()

    else:
        print(f"invalid input, please enter either C to create a set or A to access an existing set")
        menuStart()

menuStart()