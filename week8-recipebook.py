import questionary
import csv

recipeBook = {}

def save(recipe):
    file_name = f'input_output_files/{recipe}_recipe.csv'
    
    with open(file_name, mode='w', newline='') as file:
        writer = csv.writer(file)

        writer.writerow(["INGREDIENTS"])
        for i, ingredient in enumerate(recipeBook[recipe]["ingredients"], start=1):
            writer.writerow([f"{i}.", ingredient])

        writer.writerow([])#empty

        writer.writerow(["PROCEDURE"])
        for i, step in enumerate(recipeBook[recipe]["procedure"], start=1):
            writer.writerow([f"{i}.", step])

        print(f"recipe: {recipe} was saved successfully.")
        main()
    

def getIngredients():
    ingredients = []
    print("Enter the ingredients, press X to finish")

    while True:
        ingredient = questionary.text(f"{len(ingredients) + 1}.").ask()

        if ingredient is None or ingredient.upper() == "X":
            break

        if ingredient:
            ingredients.append(ingredient.strip())

    return ingredients

def getProcedure():
    procedure = []
    print("Enter the procedure, press X to finish:")

    while True:
        step = questionary.text(f"{len(procedure) + 1}.").ask() #get input and add number at the start of next line

        if step is None or step.upper() == "X":
            break

        if step:
            procedure.append(step.strip())

    return procedure


def createNewRecipe():
    recipeName = input("Please enter the name of the Recipe: ").strip()

    if not recipeName:
        print("Recipe name cannot be empty!")
        return main()
    
    ingredients = getIngredients()
    procedure = getProcedure()

    recipeBook[recipeName] = {
        "ingredients" : ingredients,
        "procedure" : procedure
    }

    print(recipeBook[recipeName])
    save(recipeName)


def loadRecipe(recipeName):
    ingredients = []
    procedure = []
    current_section = None

    file_name = f"{__file__.rsplit('/', 1)[0]}/input_output_files/{recipeName}_recipe.csv"
    try:
        with open(file_name, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)

            for row in reader:
                if not row:
                    continue

                if row[0] == "INGREDIENTS":
                    current_section = "ingredients"
                    continue
                elif row[0] == "PROCEDURE":
                    current_section = "procedure"
                    continue

                if len(row) < 2:
                    continue

                item = f"{row[0]} {row[1]}"

                if current_section == "ingredients":
                    ingredients.append(item)
                elif current_section == "procedure":
                    procedure.append(item)

    except FileNotFoundError:
        print("Recipe not found!")
        return None

    return ingredients, procedure

def accessStoredRecipes():
    recipeName = questionary.text("Which recipe would you like to access?").ask()

    if not recipeName:
        return main()

    ingredients, procedure = loadRecipe(recipeName)
    if ingredients == None or procedure == None:
        print("Recipe Not found")
        main()
    
    checklist = ([f"[INGREDIENT] {item}" for item in ingredients] +[f"[STEP] {item}" for item in procedure])
    questionary.checkbox("Recipe checklist (SPACE to check, ENTER to confirm):",choices=checklist).ask()

    main()


def main():
    print("WELCOME TO THE PYTHON RECIPE BOOK")

    action = questionary.select("What would you like to do first?", choices=("Create new Recipe", "Access Stored Recipes", "Exit")).ask()

    if action == "Create new Recipe":
        createNewRecipe()

    elif action == "Access Stored Recipes":
        accessStoredRecipes()

    else:
        return

main()