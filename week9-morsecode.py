import questionary

MORSECODE = {
  'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
  'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
  'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
  'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
  'Y': '-.--', 'Z': '--..', ' ': ' ', '0': '-----',
  '1': '.----', '2': '..---', '3': '...--', '4': '....-', '5': '.....',
  '6': '-....', '7': '--...', '8': '---..', '9': '----.',
  '&': '.-...', "'": '.----.', '@': '.--.-.', ')': '-.--.-', '(': '-.--.',
  ':': '---...', ',': '--..--', '=': '-...-', '!': '-.-.--', '.': '.-.-.-',
  '-': '-....-', '+': '.-.-.', '"': '.-..-.', '?': '..--..', '/': '-..-.',
  " ": "_"
}

def encode(message):
    encodedMessage = []

    for character in message:
        if character not in MORSECODE:
            print("Unknown Character in Message, encoding failed.")

        encodedMessage.append(MORSECODE[character]) 

    return " ".join(encodedMessage)


def decode(encodededMessage):
    morseCharacters = list(encodededMessage.split(" ", -1))
    decodedMessage = []

    for morse in morseCharacters:
        found = False

        for key, value in MORSECODE.items():
            if value == morse:
                decodedMessage.append(key)
                found = True
                break

        if not found:
            print("invalid morse code entered, please input a correclty formatted message")

    return ("".join(decodedMessage)).lower().title()


def main():
    action = questionary.select("welcome to the python morsecode translator, what would you like to do?", choices=("encode message", "decode message", "exit")).ask()

    if action == "encode message":
        message = str(input("Please enter the message to encode: \n")).strip().upper()
        print(f"Encoded Message: \n{encode(message)}")

    elif action == "decode message":
        encodedMessage = str(input("Please enter the message to decode (use spaces to separate letters, underscores to separate words): \n")).strip().upper()
        print(f"Decoded Message: \n{decode(encodedMessage)}")

    else:
        return

main()