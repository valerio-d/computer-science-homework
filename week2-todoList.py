import csv
import questionary

mainStorage = {}

def alert(text):
    print(f"{'='*len(text)} {text} {'='*len(text)}")

"""
workflow:
create / import 
        |
        v
    add todos
        |
        v
    mark priority
        |
        V
    save file 
"""

def input_formatter(user_input):
    user_input = user_input.lower().strip()
    return user_input



def save_todo(todoName, tasks):
    file_name = f'todo_{todoName}.csv'

    fieldnames = ["name", "priority", "status"]

    with open(file_name, mode='w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()  # Write header row
        writer.writerows(tasks)


def edit_todo(todoName, tasks):
    while tasks:
        choices = [task["name"] for task in tasks]

        choices.append("Exit") #add a new exit option

        selected_task = questionary.select("Select a task to complete:",choices=choices).ask()

        if selected_task == "Exit":
            save_todo(todoName, tasks)
            startMenu()
            return

        for task in tasks:
            if task["name"] == selected_task:
                tasks.remove(task)
                break

        save_todo(todoName, tasks)

    print("All tasks completed!")
    startMenu()
    
        

def import_todo():
    try:
        todoName = input("What's the name of the todolist you want to import?: ")
        fileName = f"todo_{todoName.strip()}.csv"
        
        with open(fileName, 'r') as file:    #Check whether the file actually exists, if so, proceed
            tasks = list(csv.DictReader(file)) #extract data from csv file
            edit_todo(todoName, tasks)


    except FileNotFoundError:
        print("File does not exist")


def next_task_looper():
    while True:
        next_task_question = input("create next task? y/n: ")
        if input_formatter(next_task_question) == "y":
            return True

        elif input_formatter(next_task_question) == "n":
            return False

        else:
            print("Invalid input, enter either y or n")


def input_priority(task_name):
    while True:
        priority = input_formatter(input(f"Choose priority for {task_name} ""(H)igh, (M)edium, (L)ow: "))

        if priority in ("h", "high"):
            return "high"

        elif priority in ("m", "medium"):
            return "medium"

        elif priority in ("l", "low"):
            return "low"

        print("Invalid priority.")


def add_task(tasks):
    task_name = str(input("Input the task name: \n"))

    priority = input_priority(task_name)
    status = '⭕️'

    task = {
        "name": task_name,
        "priority": priority,
        "status": status
    }

    tasks.append(task)
    

def create_todo():
    todoName = str(input("What should be the title of this todo list? ")).lower().title()

    tasks = []

    next_task = True

    while next_task == True:
        add_task(tasks)
        next_task = next_task_looper()

    if next_task == False:
        mainStorage[todoName] = tasks

        print("todo list created, saving to storage...")
        save_todo(todoName, tasks)

        print(f"successfully saved todo: {todoName} to todo_{todoName}.txt")
        edit_todo(todoName, tasks)




def startMenu():
    action = str(input("Would you like to (C)reate or (I)mport a todo list?: \n"))

    if input_formatter(action) == "c" or input_formatter(action) == "create":
        create_todo()

    elif input_formatter(action) == "i" or input_formatter(action) == "inmport":
        import_todo()

    else:
        print("please enter either C to create a todo or I to import an exisisting todo list")
        startMenu()


alert("Welcome to the Console Todo List!")
startMenu()