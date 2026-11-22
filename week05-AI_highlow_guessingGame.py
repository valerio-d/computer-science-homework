import random
import time

streak = 0
repetitions = 100

numbers = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100]

def alert(text):
    print(f"{'='*16} {text} {'='*16} \n")

def binarySearch(numList, target, upper, lower):
    start = time.time()
    numList.sort()
    lower_bound = lower
    upper_bound = upper
    mid_val = int((lower_bound + upper_bound) / 2)

    while lower_bound <= upper_bound:
        if numList[mid_val] == target:
            end = time.time()
            print(f"Target: {target} found at index {mid_val} through Binary Search in time: {end-start}.")
            return numList[mid_val], upper_bound, lower_bound

        elif numList[mid_val] >= target:
            upper_bound = mid_val - 1
            mid_val = int((lower_bound + upper_bound) / 2)
            return numList[mid_val], upper_bound, lower_bound
         
        elif numList[mid_val] <= target:
            lower_bound = mid_val + 1
            mid_val = int((lower_bound + upper_bound) / 2)
            return numList[mid_val], upper_bound, lower_bound

    end = time.time()
    print(f"Target: {target} NOT found. Searched for: {end - start}")
    return "unsuccessfull"


def play_round(numList):
    global streak 

    target = random.randint(1, 100)
    lower = 0
    upper = len(numList) - 1

    lifes = 5

    while lifes > 0:
        guess, upper, lower = binarySearch(numList, target, upper, lower)

        if guess > target:
            lifes -= 1
            print(f"Guess {guess} is too high! AI has {lifes} lives left.\n")
            guess, upper, lower = binarySearch(numList, target, upper, lower)

        elif guess < target:
            lifes -= 1
            print(f"Guess {guess} is too low! AI has {lifes} lives left.\n")
            guess, upper, lower = binarySearch(numList, target, upper, lower)

        else:
            alert(f"{'\033[1m'}{'\033[92m'} AI FOUND THE NUMBER!{'\033[0m'}")
            streak += 1
            print(f"Winstreak: {streak}")
            return

    if lifes <= 0:
        alert(f"{'\033[1m'}{'\033[91m'}AI FAILED TO FIND THE NUMBER!!!{'\033[0m'}")


for i in range(1, repetitions):
    play_round(numbers)