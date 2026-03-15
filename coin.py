"""
File Name: coin.py
Author: Tyler D. Collins
Date: 3/15/2026

Purpose: The purpose of this module is to declare a class 'Coin' that 
represents a single coin with 2 sides as Heads and Tails. This class is used to 
play the Coin Match Game contained in the Lab9_TylerCollins-1.py file.
"""

import random

class Coin:
    """Represents a single, tossable coin

    Attributes:
        __sideup (str): Private string attribute, initialized to 'Heads' or 'Tails'
    """

    def __init__(self, __sideup='Heads'):
        self.__sideup: str = __sideup

    def toss(self):
        coin_flip: int = random.randint(0,1)
        if coin_flip == 0:
            self.__sideup: str = 'Heads'
        else:
            self.__sideup: str = 'Tails'
    
    def get_sideup(self):
        return self.__sideup