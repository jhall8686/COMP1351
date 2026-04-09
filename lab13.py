def sum_and_average(input:list[int])->tuple:
    sum = 0
    for i in input:
        sum += i
    avg = sum/len(input)
    return (sum,avg)
import math

def main():
    assert sum_and_average([5, -3, 1, 8])[0] == 11 and math.isclose(sum_and_average([5, -3, 1, 8])[1], 2.75), "Incorrect sum and average for list [5, -3, 1, 8]"
    assert sum_and_average([5])[0] == 5 and math.isclose(sum_and_average([5])[1], 5.0),"Incorrect sum and average for one element"
    print("All tests passed!")
 
main()