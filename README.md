# Computer Science Homework Repository 
    ~ Valerio Dapit 
    
ㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤㅤ![Python](https://readmebadge.vercel.app/badges/python.svg)
---
### 1. Flashcards.py
A simple Python flashcard app which allows users to create flashcards sets.

Sets can then be reviewed or edited through the same interface.

**showcase:**
![reviewing a set](assets/flashcards-1.png)


---
### 2. TodoList.py
A simple to-do list program that allows to create and export todo lists. 

Multiple to-do lists can be created and exported to CSV files for easy storage and importing.

Tasks can be marked as complete directly from the interface.

**showcase**
![creating a to-do list](assets/todoListVideo.gif)


---
### 3. High-Low_GuessingGame.py
A simple Python program that gives the player 5 lives to correctly guess a randomly chosen number from 0 to 100. The game automatically hints the player to whether their guess was too high or too low. 

A streak feature is implemented, keeping track of how many rounds in a row the player guessed the number correctly.


---
### 4. PasswordStrengthChecker.py
A password strength checker program that allows the user to input a password to evaluate its strength. 

The program automatically estimates how much time it would take to crack the input password using: 

$$
\textit{Number of combinations} = N^L
$$

$$
\begin{aligned}
N &: \text{number of possible characters} \\
L &: \text{length of the password (number of characters)}
\end{aligned}
$$

![weak password](assets/weakPassword.png)
![mid password](assets/midPassword.png)
![strong password](assets/goodPassword.png)

The program also checks whether the password contains any common sequences or text like "123" or "admin", and colored text is used for an improved user experience.


---
### 5. AI_high-low_GuessingGame_solver.py
An automatic solver for the previously created High-Low Guessing Game (week 3), which uses **Binary Search** to effectively find the number each round.

![AI Guessing Correctly](assets/aiGuessing.png)
Success Rate out of 1000 rounds (5 lives per round): *<span style="color:green"><b>100%</b></span>*.


---
### 6. Automatic .txt File Search
A very simple Python pipeline which uses linear search to find a specific target in a .txt file.
e.g., looking for a specific word in a Dictionary txt file.
![Successful Search](assets/successfulSearchTXT.png)

![Invalid Search](assets/invalidSearchTXT.png)


---
### 7. Colorful Spiral with python Turtle and Recursion
A simple color spiral generator which conisists of a recursive function calling itself until the base case is reached to finish the spiral.

<p align="center">
  <img src="assets/RecursiveSpiral%20Background%20Removed.png" width="200" alt="Recursive Spiral">
  <img src="assets/recursiveSpiral.gif" width="200" alt="Recursive Spiral GIF">
</p>


---
### 8. Python console Recipe Book
An intuitive Recipe Book which allows to create, save, and access interactive recipes as .csv files from the terminal console. <br>It uses libraries like <span><u><a href="https://questionary.readthedocs.io/en/stable/index.html">questionary</a></u></span> for a more intuitive user experience and <span><u><a href="https://docs.python.org/3/library/csv.html">csv</a></u></span> to store past recipies and be able to access them even after closing the program.<br><br>
**showcase:**
![Recipe Book Showcase](assets/recipeBookShowcase.gif)


---
### 9. MorseCode Translator
A simple console morsecode translator with Python. It uses a dictionary of morsecode characters and matches them to letters in the alphabet, allowing both encoding and decoding of inputted messages. Spaces are used to separate charcters and Underscores to separate words.
<div style="width: 250px; height: 70px; padding: 10px; border: 1px solid white; margin: 0 auto;">
<p align="center">Hello World!</p>
<p align="center">.... . .-.. .-.. --- _ .-- --- .-. .-.. -.. -.-.--</p>
</div>


---
### 10. Day of the Week
A Python pipeline which uses the <span><u><a href="https://docs.python.org/3.0/library/datetime.html">datetime library</a></u></span> to provide the user with the exact day of the week of any inputted dates, including past and future dates.

```console
$ python main.py

Please enter the date in format (DD, MM, YY): 

25, 06, 10

The date: 25, 06, 2010 was a Friday.
```


---
### 11. Krillion Clone
A simple clone of <span><u><a href="https://krillion.io">Krillion</a></u></span>, a popular browser Trivia Game that prompts question and gives points based on how rare your answers are.

Uses Object Oriented Programming (OOP) to store multiple questions and answers with their corresponding rarity.

Uses `questionary.autocomplete` for an intuitive autocomplete feature when typing your answer.