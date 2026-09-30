letters = "abcdefghijklmnopqrstuvwxyz"
numbers = "0123456789"
special_char = "!""#$%&'()*+,-./:;<=>?@[\]^_`{|}~"
commonPasswords = ['123456', '12345678', '123456789', 'admin', '1234', 'Aa123456', '12345', 'password', '123', '1234567890', '12345678910', '1234567', 'Aa@123456', 'Pass@123', 'Password', '123123', 'P@ssw0rd', '111111', 'admin123', '1111', 'Pass@1234', 'Admin@123', 'abcd1234', '112233', 'Abcd@1234', '987654321', 'Aa123456@', '1q2w3e4r', 'gin', '11223344', '123123123', '987654321', 'qwertyuiop', '654321', '********', '87654321', 'abc123', 'qwerty123', '102030', 'Aaa111', 'aa123456', '12341234', 'lol123456', '11111111', 'Password@123', 'qwerty', '1q2w3e4r5t', '******', 'Az@0987654321']

class color:
        GREEN = '\033[92m'
        YELLOW = '\033[93m'
        RED = '\033[91m'
        PURPLE = '\033[95m'
        BOLD = '\033[1m'
        END = '\033[0m'

def checkLowercase(password):
    for char in password:
        if char in letters:
            return 32
    
    return 0 #basically else condition

def checkUppercase(password):
    for char in password:
        if char in letters.upper():  
            return 26
        
    return 0

def checkNumbers(password):
    for char in password:
        if char in numbers:
            return 10
        
    return 0

def checkSpecial(password):
    for char in password:
        if char in special_char:
            return 32

    return 0


def checkCommon(password):
    for common in commonPasswords:
        if common in password:
            return True
    return False

def checkWholePasswordCommon(password):
    for common in commonPasswords:
        if common == password:
            return True

    return False
         


def formatTime(seconds):
    if seconds < 0.001:
        print(f"This password is {color.PURPLE + color.BOLD + 'TRASH' + color.END}")
        return "a few milliseconds"

    if seconds < 60:
        print(f"{color.RED + color.BOLD + 'Extremely Vulnerable' + color.END} Password!!")
        return str(int(seconds)) + " seconds"

    minutes = seconds / 60
    if minutes < 60:
        print(f"{color.RED + 'Vulnerable' + color.END} Password.")
        return str(int(minutes)) + " minutes"

    hours = minutes / 60
    if hours < 24:
        print(f"{color.YELLOW + color.BOLD + 'Not Very Secure'} + color.END")
        return str(int(hours)) + " hours"

    days = hours / 24
    if days < 365:
        print(f"Password is {color.YELLOW + color.BOLD + 'Fairly Secure' + color.END}")
        return str(int(days)) + " days"

    months = days / 30
    if months<12:
        print(f"{color.YELLOW + color.BOLD + 'Solid' + color.END} Password")
        return str(int(months)) + " months"

    years = days / 365
    return str(int(years)) + " years"


def start():
    password = str(input("Please enter password to be checked: "))
    
    N = 0
    L = len(password)
    
    N = (checkLowercase(password) + checkUppercase(password) + checkNumbers(password) + checkSpecial(password))
    combinations = N ** L

    if checkCommon(password) == True:
        combinations *= 0.001
        print(f"{color.RED + color.BOLD + 'Warning' + color.END}, password contains extremly common combination/words. Password Strength may be affected.")

    elif checkWholePasswordCommon(password) == True:
        combinations *= 0.0001
        print(f"{color.RED + color.BOLD + 'Warning' + color.END}, password is part of extremely common password. Password Strength may severly be affected.")

    guessesPerSecond = 1000000000
    seconds = combinations / guessesPerSecond
    formattedTime = formatTime(seconds)
    print("Estimated cracking time: " + formattedTime)
    if "years" in formattedTime and checkCommon(password) == False and checkWholePasswordCommon(password) == False:
        print(f"{color.GREEN + color.BOLD + 'Excellent Password!!!' + color.END}")

while True:
    print(f"{'-' * 150}")
    start()