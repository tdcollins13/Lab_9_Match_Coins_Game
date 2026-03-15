"""
File Name: Lab9_TylerCollins-1.py
Author: Tyler D. Collins
Date: 3/15/2026

Purpose:
"""

from player import Player

# Function containing logic for the Match Coins Game
def main():
    # Assign players using Player class
    player_1 = Player("Player 1")
    player_2 = Player("Player 2")

    # Prompt user to begin the game, entering the while loop
    play_game = str(input("\nDo you want to toss the coins? (y/n): "))
    while play_game.lower() == 'y':

        # Each player tosses a coin
        player_1.toss_coin()
        player_2.toss_coin()

        # Obtain and output the results of the players' coin tosses
        player_1_result: str = player_1.get_coin_side()
        player_2_result: str = player_2.get_coin_side()
        print(f"\n{player_1.get_name()} tossed {player_1_result}")
        print(f"{player_2.get_name()} tossed {player_2_result}")

        # If coin sides match, player_1 takes a coin from player_2
        if player_1_result == player_2_result:
            player_1.win_coin()
            player_2.lose_coin()
            print(f"...its a Match! {player_1.get_name()} wins a coin.")
        # If coin sides differ, player_2 takes a coin from player_1
        elif player_1_result != player_2_result:
            player_1.lose_coin()
            player_2.win_coin()
            print(f"...No Match! {player_2.get_name()} wins a coin.")

        # Output an update of each player's wallet
        print(f"\n{player_1.get_name()} has {player_1.get_wallet()} coins.")
        print(f"{player_2.get_name()} has {player_2.get_wallet()} coins.")

        # Prompt the user to keep playing or end the game
        play_game = str(input("\nToss the coins again? (y/n): "))

if __name__ == "__main__":
    main()