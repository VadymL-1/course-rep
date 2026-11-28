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
print (number)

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
