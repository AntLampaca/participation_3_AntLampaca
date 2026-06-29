"""
Program Name: Main.py
Author: Antoni Labsz
Purpose: Program rolls 3 dices (d6, d10, d20) 10 times each
Starter Code: None
Date: June 28, 2026
"""
import random

class Die:
    def __init__(self, sides=6):
        self.sides = sides