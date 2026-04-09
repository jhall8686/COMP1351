from random import randint   

def passwordMaker():
    with open('data_files/usa.txt') as file:
        nameList = file.read().split('\n')
        while True:
            try:
                num = int(input("How many words do you want to concatenate? "))
                break
            except ValueError as e:
                print(e)
        password = ""
        for i in range(num):
            password += nameList[randint(0,len(nameList))].capitalize()
        return password

print(passwordMaker())
    