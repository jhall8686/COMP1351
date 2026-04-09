
def product(inputList:list[int])->int:
    p = 1
    for i in inputList:
        p*=i
    return p

def fact(input:int)->int:
    numList = []
    for i in range(input):
        numList.append(i+1)
    return product(numList)

phonebook = {
    "A": "a",
    "B": 'b',
    'C': 'c'
}
