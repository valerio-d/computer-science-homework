import datetime

def formatInput():
    try:
        userInput = input("Please enter the date in format: DD, MM, YY:\n")
        day, month, year = userInput.split()

        day = int(day.strip(","))
        month = int(month.strip(","))
        year = year.strip(",")

        if len(year) <= 2:
            year = int(year) +2000
        else:
            year = int(year)

        return (str(day) + ", " + str(month) + ", " + str(year)), datetime.datetime(year, month, day)
    except ValueError:
        print("Invalid date. Please use DD, MM, YY and enter a real date.")

date, formattedDate = formatInput()
print(f"The date: {date} was on a {'\033[1m'}{'\033[92m'}{formattedDate.strftime('%A')}{'\033[0m'}")