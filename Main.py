"""
Program Name: Main.py
Author: Antoni Labsz
Purpose: Program rolls 3 dices (d6, d10, d20) 10 times each
Starter Code: None
Date: June 28, 2026
"""
import random

class Die:
    """
    class that represents a die with a number of sides (normally 6)
    """
    def __init__(self, sides=6):
        """
        Initializes the die with the given number of sides (starts with 6)
        """
        self.sides = sides
    
    def roll_die(self):
        """
        Prints a random number between 1 and the number of sides (the number of sides corresponds to the number on the die)
        """
        print(random.randint(1, self.sides))

#create a 6 sided die and roll it 10 times
print("Rolling a 6 sided die 10 times:")
die6 = Die()
for _ in range(10):
    die6.roll_die()

#create a 10 sided die and roll it 10 times
print("Rolling a 10 sided die 10 times:")
die10 = Die(10)
for _ in range(10):
    die10.roll_die()

#create a 20 sided die and roll it 10 times
print("Rolling a 20 sided die 10 times:")
die20 = Die(20)
for _ in range(10):
    die20.roll_die()