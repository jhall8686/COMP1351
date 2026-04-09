month_number = {
    'january': 1, 'february':2, 'march':3, 'april':4, 'may':5, 'june':6,
   'july':7, 'august':8, 'september':9, 'october':10, 'november':11, 'december':12
}
month_length = {
    'january': 31, 'february':28, 'march':31, 'april':30, 'may':31, 'june':30,
   'july':31, 'august':31, 'september':30, 'october':31, 'november':30, 'december':31
}

month_input = ""
date_input = ""

def makeDate():
    month_input = input("What month is it? ")
    if month_input.lower() not in month_number.keys():
        print("Invalid month.")
        return None
    try:
        date_input = int(input("What date is it? "))
    except ValueError as e:
        print(e)
        return None
    if date_input > month_length[month_input.lower()] or date_input < 1:
        print(f"Invalid date. {month_input.lower().capitalize()} only has dates between 1 and {month_length[month_input.lower()]}")
        return None
    print(f"The date is {month_number[month_input.lower()]}/{month_length[month_input.lower()]}")


    


def main():
    makeDate()

if __name__ == '__main__':
    main()