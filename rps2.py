# ROCK, PAPER, SCISSORS

#   1. Computer makes a move - log it (x)
#   2. Player makes a move - log it (x)
#   3. Compare the moves to determine a winner (x)


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# IMPORTS AND HELPER FUNCTIONS
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
import random

def mainMenu():
    print("")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("")
    print("        WELCOME TO ROCK, PAPER, SCISSORS")
    print("")
    print("                  1. Play")
    print("                  2. Exit")
    print("")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("")



            # ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ #



def playGame():
    moves = {"rock": 0,
             "paper": 1,
             "scissors": 2,
             "r": 0,
             "p": 1,
             "s": 2}

    # Get Computer Move
    compMove = random.randint(0, 2)


    # For testing
    print("")
    print(f"Comp Move: {compMove}")
    print("")


    # Get Player Move
    validPlayerChoice = False
    while not validPlayerChoice:
        print("")
        print("Choose a move (rock/paper/scissors):")
        playerMove = input(" --> ").lower()

        if playerMove in moves.keys():
            playerMove = moves[playerMove]
            validPlayerChoice = True
        else:
            print("")
            print("Invalid choice - try again!")

    determineWinner(playerMove, compMove)

    validNextGame = False
    while not validNextGame:
        print("")
        print("Would you like to play again?")
        nextGame = input(" --> ").lower()
        if nextGame in ["yes", "y", "sure", "yep"]:
            validNextGame = True
            nextGame = True
        elif nextGame in ["no", "n", "quit", "exit"]:
            validNextGame = True
            nextGame = False
        else:
            print("")
            print("I'm not sure what that means! Try again?")

    return nextGame



                # ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ #



def determineWinner(pM, cM):
    # ((pM - cM + 1) % 3) - 1 is our formula for figuring out who won

    gameOvers = {-1: "Too bad - you lost! Better luck next time!",
                 0: "Good try! You tied the computer!",
                 1: "Way to go! You won!"}

    outcome = ((pM - cM + 1) % 3) - 1

    print("")
    print(gameOvers[outcome])


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION DEFINITION
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def main():
    validMenuChoice = False
    while not validMenuChoice:
        mainMenu() # Prints out the main menu
        menuChoice = input(" --> ").lower()

        print(menuChoice)
        if menuChoice in ["1", "1.", "play", "1. play", "play game"]:
            appOn = True
            validMenuChoice = True
        elif menuChoice in ["2", "2.", "exit", "2. exit", "quit"]:
            appOn = False # Exits the application
            validMenuChoice = True
        else:
            print("")
            print("Invalid choice - try again!")

    while appOn:
        appOn = playGame()


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION CALL
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
main()
