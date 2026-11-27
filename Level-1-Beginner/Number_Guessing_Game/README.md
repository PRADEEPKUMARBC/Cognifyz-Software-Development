# Number Guessing Game

## 1. Project Overview

The Number Guessing Game is a simple text-based Python application developed as part of the **Cognifyz Technologies Software Development Internship – Level 1, Task 1**.

In this game, the computer randomly generates a secret number between 1 and 10. The player must guess the correct number within 7 attempts.

The game provides hints to help the player identify the secret number.

## 2. Objective

The objective of this project is to develop a basic interactive game using Python conditional statements and loops.

## 3. Features

- Generates a random secret number between 1 and 10.
- Provides 7 attempts to guess the number.
- Displays a hint when the guess is too high or too low.
- Displays a congratulatory message when the player guesses correctly.
- Displays the secret number after the guessing process.
- Uses a simple command-line interface.

## 4. Technologies Used

- **Programming Language:** Python
- **Module:** Random (built-in Python module)
- **Concepts:** Variables, user input, conditional statements, while loop, break statement and formatted strings.

## 5. Project Structure

```text
Task_1_Number_Guessing/
│
├── number_guessing_game.py
├── README.md
└── test_case.md
```

## 6. How to Run the Project

### Step 1: Install Python

Download and install Python from:

https://www.python.org/downloads/

### Step 2: Open the Project Folder

Open the project folder using VS Code or a terminal.

### Step 3: Run the Program

Execute the following command:

```bash
python number_guessing_game.py
```

## 7. Game Rules

1. The computer generates a random number between 1 and 10.
2. The player gets 7 attempts.
3. Enter a number to guess the secret number.
4. If the guess is greater than the secret number, the game displays "Your guess is too high".
5. If the guess is smaller than the secret number, the game displays "Your guess is too low".
6. If the guess is correct, the game displays a congratulatory message.
7. The game ends when the player guesses correctly or uses all 7 attempts.

## 8. Python Concepts Used

| Concept | Purpose |
|---|---|
| `import random` | Imports the random module |
| `random.randint(1, 10)` | Generates the secret number |
| `input()` | Accepts the player's guess |
| `while` loop | Repeats the guessing process |
| `if` statement | Checks whether the guess is too high |
| `elif` statement | Checks whether the guess is too low |
| `else` statement | Checks whether the guess is correct |
| `break` | Stops the loop when the player wins |
| `attempts -= 1` | Decreases the remaining attempts |

## 9. Expected Output

```text
----------------------------------------
WELCOME TO NUMBER GUESSING GAME
----------------------------------------
I Give a secret number between 1 to 10
You have 7 attwmpts to guess it

Enter the number for guess : 5
Your guess is too low
You have 6 attempts left.

Enter the number for guess : 8
Your guess is too high
You have 5 attempts left.

Enter the number for guess : 7
Congratulations! You guessed the number correctly.
The secret number is 7
----------------------------------------
```

*Note: The output above is an example. The actual secret number is randomly generated every time the program runs.*

## 10. Conclusion

This project helped me understand the fundamentals of Python programming, including random number generation, user input, conditional statements, loops and basic game logic.

It also improved my understanding of how to build simple interactive applications using Python.

**Internship:** Cognifyz Technologies  
**Level:** Level 1 – Beginner  
**Task:** Task 1 – Develop a Basic Text-Based Game