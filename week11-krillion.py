import questionary
import random

input("Welcome to Krillion - press enter to start diving: ")

class Question:
    def __init__(self, id:str, prompt:str, answers:dict):
        self.question_id = id
        self.__prompt = prompt
        self.__answers = answers

    def get_answers(self):
        return self.__answers

    def promptQuestion(self):
        answer = questionary.autocomplete(
            self.__prompt, choices=list(self.__answers.keys())
        ).ask()
        return answer


question_1 = Question("countries", "Name a country in Europe", answers={
    "Germany":"Common", "France": "Common", "Italy": "Common", "Spain": "Common", "England": "Common", 
    "Portugal": "Rare", "Belgium": "Rare", "Austria": "Rare", "Greece": "Rare", "Poland": "Rare", "Norway": "Rare", 
    "Slovenia": "Niche", "Estonia": "Niche", "Latvia": "Niche", "Albania": "Niche", "Luxembourg": "Niche", "Moldova": "Niche", "Andorra": "Niche"})

question_2 = Question("fast_food", "Name a fast-food restaurant", answers={
    "McDonald's": "Common", "Burger King": "Common", "KFC": "Common", "Subway": "Common", "Domino's": "Common",
    "Five Guys": "Rare", "Taco Bell": "Rare", "Wendy's": "Rare", "Popeyes": "Rare", "Pizza Hut": "Rare",
    "Shake Shack": "Niche", "Chipotle": "Niche", "Raising Cane's": "Niche","Whataburger": "Niche", "Jollibee": "Niche", "Carl's Jr.": "Niche"
})

question_3 = Question("video_games", "Name a popular video game", answers={
    "Minecraft": "Common", "Fortnite": "Common", "FIFA / EA Sports FC": "Common", "GTA": "Common", "Roblox": "Common",
    "Rocket League": "Rare", "Overwatch": "Rare", "Valorant": "Rare", "Terraria": "Rare", "Among Us": "Rare", "The Sims": "Rare",
    "Stardew Valley": "Niche", "Hollow Knight": "Niche", "Celeste": "Niche", "Dead by Daylight": "Niche", "Subnautica": "Niche", "Cuphead": "Niche"
})

question_4 = Question("ocean_animals", "Name an animal that lives in the ocean", answers={
    "Shark": "Common", "Dolphin": "Common", "Whale": "Common", "Octopus": "Common", "Crab": "Common",
    "Jellyfish": "Rare", "Seahorse": "Rare", "Stingray": "Rare", "Lobster": "Rare", "Seal": "Rare", "Eel": "Rare",
    "Manta ray": "Niche", "Narwhal": "Niche", "Moray eel": "Niche", "Pufferfish": "Niche", "Sea cucumber": "Niche", "Mantis shrimp": "Niche"
})

question_5 = Question("clothing_brands", "Name a clothing brand", answers={
    "Nike": "Common", "Adidas": "Common", "Puma": "Common", "Zara": "Common", "H&M": "Common",
    "Levi's": "Rare", "New Balance": "Rare", "Converse": "Rare", "Tommy Hilfiger": "Rare", "Calvin Klein": "Rare", "Lacoste": "Rare",
    "Carhartt": "Niche", "Patagonia": "Niche", "Champion": "Niche", "Dickies": "Niche", "Superdry": "Niche", "Fred Perry": "Niche"
})

question_6 = Question("superheroes", "Name a superhero", answers={
    "Spider-Man": "Common", "Batman": "Common", "Superman": "Common", "Iron Man": "Common", "Hulk": "Common",
    "Thor": "Rare", "Wonder Woman": "Rare", "Flash": "Rare", "Aquaman": "Rare", "Wolverine": "Rare", "Black Panther": "Rare",
    "Ant-Man": "Niche", "Daredevil": "Niche", "Green Lantern": "Niche", "Moon Knight": "Niche", "Hawkeye": "Niche", "Doctor Strange": "Niche"
})

question_7 = Question("pizza_toppings", "Name a pizza topping", answers={
    "Cheese": "Common", "Pepperoni": "Common", "Mushrooms": "Common", "Ham": "Common", "Olives": "Common",
    "Pineapple": "Rare", "Onions": "Rare", "Chicken": "Rare", "Salami": "Rare", "Peppers": "Rare", "Bacon": "Rare",
    "Artichokes": "Niche", "Rocket": "Niche", "Anchovies": "Niche", "Jalapeños": "Niche", "Sweetcorn": "Niche", "Spinach": "Niche"
})

question_8 = Question("car_brands", "Name a famous car brand", answers={
    "BMW": "Common", "Mercedes-Benz": "Common", "Audi": "Common", "Volkswagen": "Common", "Toyota": "Common",
    "Ferrari": "Rare", "Porsche": "Rare", "Ford": "Rare", "Honda": "Rare", "Lamborghini": "Rare", "Tesla": "Rare",
    "Maserati": "Niche", "Renault": "Niche", "Skoda": "Niche", "Peugeot": "Niche", "Volvo": "Niche", "Subaru": "Niche", "Opel": "Niche"
})

question_9 = Question("fruits", "Name a fruit", answers={
    "Apple": "Common", "Banana": "Common", "Orange": "Common", "Strawberry": "Common", "Grape": "Common",
    "Mango": "Rare", "Pineapple": "Rare", "Watermelon": "Rare", "Kiwi": "Rare", "Peach": "Rare", "Pear": "Rare",
    "Passion fruit": "Niche", "Papaya": "Niche", "Dragon fruit": "Niche", "Pomegranate": "Niche", "Guava": "Niche", "Lychee": "Niche"
})

question_10 = Question("football_clubs", "Name a famous football club", answers={
    "Real Madrid": "Common", "Barcelona": "Common", "Manchester United": "Common", "Liverpool": "Common", "Bayern Munich": "Common",
    "Arsenal": "Rare", "Chelsea": "Rare", "Manchester City": "Rare", "PSG": "Rare", "Juventus": "Rare", "AC Milan": "Rare",
    "Benfica": "Niche", "Ajax": "Niche", "Porto": "Niche", "Napoli": "Niche", "Borussia Dortmund": "Niche", "Atlético Madrid": "Niche", "Celtic": "Niche"
})

question_11 = Question("european_capitals", "Name a European capital city", answers={
    "London": "Common", "Paris": "Common", "Rome": "Common", "Berlin": "Common", "Madrid": "Common",
    "Amsterdam": "Rare", "Lisbon": "Rare", "Vienna": "Rare", "Prague": "Rare", "Athens": "Rare", "Stockholm": "Rare",
    "Sarajevo": "Niche", "Ljubljana": "Niche", "Tallinn": "Niche", "Riga": "Niche", "Vilnius": "Niche",
    "Bratislava": "Niche", "Skopje": "Niche", "Podgorica": "Niche", "Vaduz": "Niche", "Chisinau": "Niche", "Tirana": "Niche"
})

question_12 = Question("board_games", "Name a board game", answers={
    "Chess": "Common", "Monopoly": "Common", "Scrabble": "Common", "Cluedo": "Common", "Risk": "Common",
    "Catan": "Rare", "Ticket to Ride": "Rare", "Battleship": "Rare", "Trivial Pursuit": "Rare",
    "Carcassonne": "Rare", "Pandemic": "Rare",
    "Azul": "Niche", "Dixit": "Niche", "7 Wonders": "Niche", "Dominion": "Niche",
    "Wingspan": "Niche", "Terraforming Mars": "Niche", "Codenames": "Niche", "Scythe": "Niche"
})

question_13 = Question("musical_instruments", "Name a musical instrument", answers={
    "Guitar": "Common", "Piano": "Common", "Drums": "Common", "Violin": "Common", "Flute": "Common",
    "Saxophone": "Rare", "Trumpet": "Rare", "Cello": "Rare", "Clarinet": "Rare", "Harp": "Rare", "Trombone": "Rare",
    "Theremin": "Niche", "Sitar": "Niche", "Oud": "Niche", "Kalimba": "Niche", "Didgeridoo": "Niche",
    "Banjo": "Niche", "Accordion": "Niche", "Marimba": "Niche", "Bagpipes": "Niche"
})

question_14 = Question("dog_breeds", "Name a dog breed", answers={
    "Labrador Retriever": "Common", "Golden Retriever": "Common", "German Shepherd": "Common",
    "Poodle": "Common", "Bulldog": "Common",
    "Beagle": "Rare", "Dachshund": "Rare", "Siberian Husky": "Rare", "Border Collie": "Rare",
    "Rottweiler": "Rare", "Corgi": "Rare", "Shih Tzu": "Rare",
    "Vizsla": "Niche", "Basenji": "Niche", "Whippet": "Niche", "Weimaraner": "Niche",
    "Samoyed": "Niche", "Leonberger": "Niche", "Shar Pei": "Niche", "Akita Inu": "Niche",
    "Newfoundland": "Niche", "Finnish Spitz": "Niche"
})

question_15 = Question("desserts", "Name a dessert", answers={
    "Ice cream": "Common", "Cheesecake": "Common", "Brownie": "Common", "Doughnut": "Common", "Tiramisu": "Common",
    "Churros": "Rare", "Baklava": "Rare", "Crème brûlée": "Rare", "Panna cotta": "Rare",
    "Profiteroles": "Rare", "Macarons": "Rare", "Pavlova": "Rare",
    "Knafeh": "Niche", "Kulfi": "Niche", "Canelé": "Niche", "Clafoutis": "Niche",
    "Tres leches cake": "Niche", "Kouign-amann": "Niche", "Basbousa": "Niche",
    "Sticky toffee pudding": "Niche", "Mochi": "Niche"
})

question_16 = Question("asian_countries", "Name a country in Asia", answers={
    "China": "Common", "Japan": "Common", "India": "Common", "Thailand": "Common", "South Korea": "Common",
    "Indonesia": "Rare", "Vietnam": "Rare", "Philippines": "Rare", "Malaysia": "Rare",
    "Singapore": "Rare", "Nepal": "Rare", "Sri Lanka": "Rare",
    "Bhutan": "Niche", "Laos": "Niche", "Cambodia": "Niche", "Mongolia": "Niche",
    "Myanmar": "Niche", "Brunei": "Niche", "Timor-Leste": "Niche", "Kyrgyzstan": "Niche",
    "Uzbekistan": "Niche", "Tajikistan": "Niche", "Turkmenistan": "Niche"
})

question_17 = Question("constellations", "Name a constellation", answers={
    "Orion": "Common", "Ursa Major": "Common", "Cassiopeia": "Common", "Leo": "Common", "Scorpius": "Common",
    "Taurus": "Rare", "Gemini": "Rare", "Cygnus": "Rare", "Pegasus": "Rare",
    "Andromeda": "Rare", "Aquarius": "Rare",
    "Lyra": "Niche", "Aquila": "Niche", "Corvus": "Niche", "Delphinus": "Niche",
    "Lupus": "Niche", "Centaurus": "Niche", "Boötes": "Niche", "Canes Venatici": "Niche",
    "Piscis Austrinus": "Niche"
})

question_18 = Question("world_landmarks", "Name a famous landmark", answers={
    "Eiffel Tower": "Common", "Colosseum": "Common", "Statue of Liberty": "Common",
    "Big Ben": "Common", "Great Wall of China": "Common",
    "Machu Picchu": "Rare", "Petra": "Rare", "Angkor Wat": "Rare",
    "Christ the Redeemer": "Rare", "Sagrada Família": "Rare",
    "Borobudur": "Niche", "Chichén Itzá": "Niche", "Alhambra": "Niche",
    "Mont-Saint-Michel": "Niche", "Neuschwanstein Castle": "Niche",
    "Moai statues": "Niche", "Lalibela churches": "Niche", "Pamukkale": "Niche"
})

question_19 = Question("spices", "Name a spice", answers={
    "Cinnamon": "Common", "Cumin": "Common", "Paprika": "Common", "Turmeric": "Common",
    "Chili powder": "Common", "Ginger": "Common",
    "Cardamom": "Rare", "Cloves": "Rare", "Nutmeg": "Rare", "Coriander": "Rare",
    "Saffron": "Rare", "Sumac": "Rare",
    "Fenugreek": "Niche", "Asafoetida": "Niche", "Ajwain": "Niche",
    "Nigella seeds": "Niche", "Grains of paradise": "Niche", "Long pepper": "Niche",
    "Mahleb": "Niche", "Annatto": "Niche", "Mace": "Niche"
})

question_20 = Question("mythical_creatures", "Name a mythical creature", answers={
    "Dragon": "Common", "Unicorn": "Common", "Mermaid": "Common",
    "Vampire": "Common", "Werewolf": "Common",
    "Phoenix": "Rare", "Griffin": "Rare", "Centaur": "Rare",
    "Minotaur": "Rare", "Cyclops": "Rare", "Siren": "Rare",
    "Kelpie": "Niche", "Selkie": "Niche", "Banshee": "Niche",
    "Kitsune": "Niche", "Basilisk": "Niche", "Djinn": "Niche",
    "Roc": "Niche", "Wendigo": "Niche", "Leshy": "Niche"
})

question_bank = [question_1, question_2, question_3, question_4, question_5, question_6, question_7, question_8, question_9, question_10, question_11, question_12, question_13, question_14, question_15, question_16, question_17, question_18, question_19, question_20]
already_asked = []

def selectQuestion():
    available_questions = []
    for question in question_bank:
        if question not in already_asked:
            available_questions.append(question)

    selected = random.choice(available_questions)
    already_asked.append(selected)
    return selected 

def matchScore(rarity):
    rarity = rarity.casefold()
    if rarity == "common":
        print(f"Answer is {'\033[96m'}COMMON{'\033[0m'}")
        return 10

    elif rarity == "rare":
        print(f"Answer is {'\033[93m'}RARE{'\033[0m'}")
        return 25

    elif rarity == "niche":
        print(f"Answer is {'\033[35m'}NICHE{'\033[0m'}")
        return 50
    
    raise ValueError(f"Unknown rarity: {rarity}")

def gameRound(turn=0):
    question = selectQuestion()
    user_answer = question.promptQuestion()

    answers_dictionary = question.get_answers()

    answer_rarity = answers_dictionary.get(user_answer)
    if answer_rarity is None:
        print(f"answer: {user_answer} not valid")
        return 0

    return matchScore(answer_rarity)

def main():
    score = 0

    for i in range(0, 7):
        score += gameRound(i)

    print(f"Final Score: {score}")


main()