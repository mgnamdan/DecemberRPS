# ROCK, PAPER, SCISSORS

#   1. Computer makes a move - log it (x)
#   2. Player makes a move - log it (x)
#   3. Compare the moves to determine a winner (x)


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# IMPORTS AND HELPER FUNCTIONS
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
import random


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION DEFINITION
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def main():
    appOn = True
    while appOn:
        # Computer chooses a move
        moves = ["rock", "paper", "scissors"]

        compChoice = random.choice(moves)

        # Player chooses a move
        validPlayerChoice = False
        while not validPlayerChoice:
            print("")
            playerChoice = input("Choose a move (rock/paper/scissors): ").lower()

            if playerChoice in ["rock", "paper", "scissors", "quit", "exit"]:
                validPlayerChoice = True
            else:
                print("Invalid choice - please choose again!")

        if playerChoice in ["quit", "exit"]:
            appOn = False
        else:
            print("")

            # Determine winner
            if playerChoice == "rock":
                if compChoice == "rock":
                    print(f"Tie game - you both chose {playerChoice}!")
                elif compChoice == "paper":
                    print(f"Computer wins! {compChoice} beats {playerChoice}!")
                else:
                    print(f"You win! {playerChoice} beats {compChoice}!")

            elif playerChoice == "paper":
                if compChoice == "rock":
                    print(f"You win! {playerChoice} beats {compChoice}!")
                elif compChoice == "paper":
                    print(f"Tie game - you both chose {playerChoice}!")
                else:
                    print(f"Computer wins! {compChoice} beats {playerChoice}!")

            else:
                if compChoice == "rock":
                    print(f"Computer wins! {compChoice} beats {playerChoice}!")
                elif compChoice == "paper":
                    print(f"You win! {playerChoice} beats {compChoice}!")
                else:
                    print(f"Tie game - you both chose {playerChoice}!")

            # Prompt another game
            validNextGame = False
            while not validNextGame:
                print("")
                nextGame = input("Would you like to play again? (y/n) ").lower()

                if nextGame in ["yes", "y"]:
                    validNextGame = True
                elif nextGame in ["no", "n"]:
                    validNextGame = True
                    appOn = False
                else:
                    print("Invalid choice - try again!")




# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION CALL
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
main()
