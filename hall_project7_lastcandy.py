"""
Creates a game called Last Candy, a terminal-based game where you try to take the last piece of candy.
File Name: hall_project7_lastcandy.py
Date: 10/27/23
Course: COMP1351
Assignment: Uses lists, functions, and loops to manipulate a list and take user input.
Collaborators: NONE
Internet Sources: NONE
"""

#Opening text
print("Welcome to Last Candy! \n\nThere are six boxes, each with seven pieces of candy. \nTwo players take turns. On your turn,\nyou choose a box and enter how many candies you want to take.\nYou must take at least one candy. \nThe person who takes the last piece of candy wins!\n")
#Initializes the boxes list
boxes = []
for i in range(6):
    boxes.append(7)

#Gets player names and stores them in a list for access later.
names = [input("Player 1, what is your name? "),
        input("Player 2, what is your name? ")]

#Actually runs the game.
def displayGame(boxes:list)->None:
    while boxes != [0, 0, 0, 0, 0, 0]:
        #Keeps track of whose turn it is
        i = 0
        i+=1
        if i % 2 == 0:
            player = 1
        else:
            player = 0
        
        #Print the game board at the beginning of each iteration
        gameBoard(boxes)

        #ask player what box they pick
        
        boxInput = int(input(f"{names[player]}: what box number? "))
        while not isValid(boxInput,boxes):
            if boxInput > 6:
                print("Please pick a box number between 1 and 6.")
                boxInput = int(input(f"{names[player]}: what box number? "))
            elif boxes[boxInput-1] == 0:
                print("Please pick a box with candies in it. ")
                boxInput = int(input(f"{names[player]}: what box number? "))
        
        #ask player how many candies they take out
        candyInput = int(input(f"How many candies would you like to take from {boxInput}? "))
        while candyInput > boxes[boxInput-1]:
            print(f"You can only take as many as {boxes[boxInput-1]} from box {boxInput}.")
            candyInput = int(input(f"How many candies would you like to take from {boxInput}? "))
        
        #updating the boxes list
        boxes[boxInput-1] -= candyInput
        #print(boxes)
        
    #Winning the Game
    print(f"Congratulations, {names[i]}! You took the last candy.")
#Draws the fancy game board with boxes using the boxes list initialized earlier (called at the start of each displayGame() iteration).
def gameBoard(boxes:list)->None:
    print("-----   -----   -----   -----   -----   -----")
    print(f"| {boxes[0]} |   | {boxes[1]} |   | {boxes[2]} |   | {boxes[3]} |   | {boxes[4]} |   | {boxes[5]} |   ")
    print("-----   -----   -----   -----   -----   -----")
#Checks all conditions for the inputted box to be valid (used above).
def isValid(input:int,boxes:list)->bool:
    if input > 6:
        return False
    if boxes[input-1] == 0:
        return False
    return True

#Runs the program on __main__ thread
def main():
    displayGame(boxes)

if __name__ == "__main__":
    main()