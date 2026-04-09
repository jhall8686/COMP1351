
def isLeapYear()->None:
    
    while True:
        
        while True:    
            year = int(input("Please input a valid year between 1582 to 2000. Inputting a negative year will end the program. "))
            if year < 0:
                return None
            if year < 1582:
                print("Please choose a year from 1582 to now. ")
            else: break
        if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
            print(True)
        else: print(False)


isLeapYear()

