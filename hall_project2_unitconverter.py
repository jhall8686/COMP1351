"""
Program that converts from meters to feet/inches
File Name: hall_project2_unitconverter.py
Date: 9/20/2023 
Course: COMP1351
Assignment: Create a unit converter
Collaborators: None
Internet Sources: https://www.geeksforgeeks.org/floor-ceil-function-python/ 
(I knew floor() in other languages but didn't know that it was a separate library in python)
"""

#imports floor function
from math import floor

morf = input("Input \'A\' to convert m to ft/in \nInput \'B\' to convert ft to m   ")
if morf == "A":
    #define a variable as user input
    meters = float(input("Enter the height in meters: "))
    if meters <= 0:
        print("There's no such thing as negative heights!")
    #converts meters into feet and inches
    else:
        feet = 3.281 * meters
        print(feet)
        feet_int = floor(feet)
        inches = (feet - feet_int)*12
        #prints final ft and in values
        print(f"a height of {meters} meters is {feet_int} feet and {inches:.2f} inches.")
else:
    feet = float(input("Enter the feet portion of the height: "))
    inches = float(input("Enter the inches portion of the height: "))
    if feet <= 0 or inches <= 0:
        print("There's no such thing as negative height!")
    else:
        totalft = feet + inches/12
        meters = totalft/3.281
        print(f"A height of {feet} feet and {inches} inches is {meters:.2f} meters.")