import random

streak = 0

def alert(message):
    print(f"{'=' * 16} {message} {'=' * 16}\n")


def play_round():
    global streak
    target = random.randint(0, 100)
    lifes = 5

    while lifes > 0:
        guess = int(input("Please guess a number: "))

        if guess > target:
            lifes -= 1
            print(f"Your guess is too high! You have {lifes} lives left.")

        elif guess < target:
            lifes -= 1
            print(f"Your guess is too low! You have {lifes} lives left.")

        else:
            alert("YOU WON!")
            streak += 1
            print(f"Winstreak: {streak}")
            return

    alert("You LOST :( Try again.")
    streak = 0


def main():
    alert("Welcome to the High-Low Guessing Game!")

    while True:
        play_round()
main()