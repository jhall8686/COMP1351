#1
"""def contains(l:list[int],target:int)->bool:
    for i in l:
        if i == target:
            return True
    return False
assert contains([1, 5, 2, 6, 9, 0], 5)==True, "5 is in the list"
assert contains([1, 10, 2, 6, 9, 0], 5)==False, "5 is not in the list"
assert contains([5, 1, 2, 6, 9], 5)==True, "5 is in the list"
assert contains([1, 2, 6, 9, 5], 5)==True, "5 is in the list"
assert contains([], 5)==False, "5 is not in an empty list"
print("All tests passed!")"""

#4
"""
poker_hand = [("Ace", "Spades"), ("King", "Hearts"), ("Queen", "Diamonds"), ("Jack", "Hearts"), ("2", "Clubs")]

values = []
suits = []

for i in poker_hand:
    values.append(i[0])
    suits.append(i[1])
print(values)
print(suits)"""

#5

card_values = ["Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"]
card_suits = ["Spades", "Hearts", "Diamonds", "Clubs"]
deck = []

for i in range(len(card_values)):
    for j in range(len(card_suits)):
        deck.append((card_values[i],card_suits[j]))
print(len(deck))
print(deck)