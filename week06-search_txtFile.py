def searchInFile(file, target):
    with open(file, "r") as dictionary:
        words = dictionary.read().splitlines()

    found = False

    print(f"Looking for {target} in {file}...")

    for idx, word in enumerate(words, start=1):
        if word == target:
            print(f"{'\033[92m'}{'\033[1m'}Found{'\033[0m'}{'\033[92m'} {target} in {file} on line {idx}{'\033[0m'}")
            found = True

            break

    if not found:
        print(f"{'\033[91m'}Couldn't find word: {target} in {file} :({'\033[0m'}")


def main(file):
    target = input("Please input target: ").strip().lower()

    print(f"\n{'='*10} txt File Search Initiated {'='*10}")

    searchInFile(file, target)


main("input_output_files/dictionary.txt")