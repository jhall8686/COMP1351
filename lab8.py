def max_of_three(a:int,b:int,c:int) -> int:
    if a >= b and a >= c:
        max = a
    elif b >= a and b >= c:
        max = b
    elif c >= a and c >= b:
        max = c
    return max
    print(f'{max} should be the maximum')

def is_even(a: int) -> bool:
    return a % 2 == 0
    print(f'{a} is even')
assert is_even(0)==True, "0 is even"
assert is_even(12)==True, "12 is even"
assert is_even(23)==False, "23 is odd"
assert is_even(-3)==False, "-3 is odd"
print("All tests passed!")