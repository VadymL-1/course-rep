# Number Guessing Game (Python)

## Task description

Write a Python program that uses a function to check a user's guess against a randomly generated number from 1 to 100.

The program should:
1. Generate a random number and store it in a variable.
2. Ask the user to guess the number.
3. Check if inputed data is number in requested range
4. Allow a maximum of **5 attempts**.
5. If the guess is correct, display a congratulatory message and stop.
6. If the guess is incorrect, display `Too high` or `Too low` and let the user try again.
7. If all 5 attempts are used, display a message containing the correct number.

## Project files

```text
homework_10/
├── homework_10.py
├── random_py_result.png
└── README.md
```

## Source code

The program uses the `random` module to generate the number and a separate function, `gues_check()`, to compare the user's guess with it.

```python
#!/usr/bin/python3

import random

def gues_check(number, guess):
    if (number == guess):
        result_string = (f"You win, correct number is {guess}")
        win = True
    elif (number < guess):
        result_string = ("Too high:) try one more time")
        win = False    
    elif (number > guess):
        result_string = ("Too low:) try one more time")
        win = False
    return result_string, win
    

number = random.randrange(1, 101)

for i in range (0,5):
    guess = input("Pass your number: ")
    if (guess.isdigit() == False):
        print ("That's not fair, use only numbers")
        continue
    else:
        if (int(guess) < 1 or int(guess) > 100):
            print ("No no no mister fish, the number should be from 1 to 100")
            continue
        else:
            result, win = gues_check (int(number), int(guess))
            print (result)
            if (win == True):
                break
            elif (i == 4):
                print (f"Oh no, you do not have additional tries, your number is {number}. The next time will be the lucky one")
```

## How the program works

1. `import random` imports Python's random-number module.
2. `gues_check(number, guess)` receives the generated number and the user's guess.
3. The function compares both values:
   - If they are equal, it returns a winning message and `True`.
   - If the guess is greater than the generated number, it returns `Too high:)` and `False`.
   - If the guess is lower than the generated number, it returns `Too low:)` and `False`.
4. `random.randrange(1, 101)` generates the number used by the game.
5. `guess.isdigit()` used to check if user input number
6. The `for` loop runs up to five times, giving the user a maximum of five guesses.
7. When the function reports a win, `break` exits the loop.
8. If the fifth guess is incorrect, the program displays the generated number.

## Example execution

The screenshot below shows an example run. The user enters five guesses; the program gives feedback after each incorrect guess and reports the correct number when it is guessed.

![Number guessing game execution](random_py_result.png)
