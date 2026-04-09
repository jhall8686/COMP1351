
def hasNumbers(s:str)->bool:
    for i in s:
        if i.isnumeric():
            return True
    return False
def hasSpecial(s:str)->bool:
    for i in s:
        if i == '@' or i == '!':
            return True
    return False

def checkPass():
    password = input("Please enter your password: ")
    if not hasNumbers(password):
        print("Invalid password. Your password must contain a number.")
    elif len(password) < 10:
        print("Invalid password. Your password must have at least 10 characters.")
    elif not hasSpecial(password):
        print("Invalid password. Your password must contain @ or !.")
    else:
        print("Your password is valid.")
