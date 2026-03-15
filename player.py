"""
File Name: player.py
Author: Tyler D. Collins
Date: 3/15/2026

Purpose:
"""

from coin import Coin

class Player:
    """Represents an individual player

    Attributes:
        __name (str): A private string attribute that gives the player a name \
        (e.g. 'Player 1')
        __wallet (int): A private integer attribute representing the player's \
        wallet, initialized to 20
        __coin (instance): A private attribute representing an instance of the \
        Coin class (e.g., self.__coin = Coin()).
    """

    def __init__(self, name: str):
        self.__name: str = name
        self.__wallet: int = 20
        self.__coin = Coin()

    def toss_coin(self):
        self.__coin.toss()
    
    def get_coin_side(self):
        return self.__coin.get_sideup()
    
    def win_coin(self):
        self.__wallet += 1
    
    def lose_coin(self):
        self.__wallet -= 1

    def get_wallet(self):
        return self.__wallet
    
    def get_name(self):
        return self.__name