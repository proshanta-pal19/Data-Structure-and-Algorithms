# Given an integer array, move all 0's to the end of the array while keeping the order of non-zero elements. Do it in-place. 

'''
Pseudocode: (brute)
FUNCTION move_zeroes_brute(arr):
    SET new_arr to empty array

    FOR EACH value IN arr:
        IF value != 0:
            APPEND value to new_arr

    SET zero_count to size of arr - size of new_arr
    
    REPEAT zero_count times:
        APPEND 0 to new_arr

    FOR i from 0 to (size of arr - 1):
        SET arr[i] to new_arr[i]
    
    RETURN arr
'''

from typing import List

def move_zeroes_brute(arr: List[int]) -> List[int]:
    new_arr: List[int] = []

    for value in arr:
        if value != 0:
            new_arr.append(value) 

    zero_count: int = len(arr) - len(new_arr)  

    for _ in range(zero_count):             
        new_arr.append(0)

    for i in range(len(arr)):
        arr[i] = new_arr[i]   

    return arr          

print(move_zeroes_brute([0, 1, 0, 3, 12]))
print(move_zeroes_brute([4, -6, 0, 1, 5]))
print(move_zeroes_brute([0, 1, 0]))
print(move_zeroes_brute([0, 0, 0]))
print(move_zeroes_brute([1, 0, -1]))
print(move_zeroes_brute([]))

# Time: O(n), because 
# The 1st loop traverse the entire array to append non-zero elements ~ take n operations
# The 2nd loop traverse how many zero on the array ~ rougly n operations
# The 3rd loop traverse the entire array to change the original array ~ n operations
# So, n + n + n = 3n ~ O(n)

# Space: O(n), because we're using an array to store the elements


'''
Pseudocode: (better)
FUNCTION move_zeroes_better(arr):
    SET pos to 0

    FOR i from 0 to (size of arr - 1):
        IF arr[i] != 0:
            arr[pos] = arr[i]
            SET pos to one step forward  
    
    FOR i from pos to (size of arr -1):
        arr[i] = 0
    
    RETURN arr
'''

def move_zeroes_better(arr: List[int]) -> List[int]:
    pos: int = 0

    for i in range(0, len(arr)):
        if arr[i] != 0:
            arr[pos] = arr[i]
            pos += 1

    for i in range(pos, len(arr)):
        arr[i] = 0

    return arr
    
print(move_zeroes_better([0, 1, 0, 3, 12]))
print(move_zeroes_better([4, -6, 0, 1, 5]))
print(move_zeroes_better([0, 1, 0]))
print(move_zeroes_better([0, 0, 0]))
print(move_zeroes_better([1, 0, -1]))
print(move_zeroes_better([]))

# Time: O(n), because the 1st traversal places non-zero values and 2nd traversal fills the remaining positions with 0's
# Space: O(1), because the array is modified in-place using pos variable, no extra array is used here


'''
Pseudocode: (optimal)
FUNCTION move_zeroes_optimal(arr):
    SET pos to 0

    FOR i from 0 to (size of arr - 1):
        IF arr[i] != 0:
            SWAP arr[i] and arr[pos]
            SET pos one step forward

    RETURN arr 
'''

def move_zeroes_optimal(arr: List[int]) -> List[int]:
    pos = 0

    for i in range(len(arr)):
        if arr[i] != 0:
            arr[i], arr[pos] = arr[pos], arr[i]
            pos += 1

    return arr

print(move_zeroes_optimal([0, 1, 0, 3, 12]))
print(move_zeroes_optimal([4, -6, 0, 1, 5]))
print(move_zeroes_optimal([0, 1, 0]))
print(move_zeroes_optimal([0, 0, 0]))
print(move_zeroes_optimal([1, 0, -1]))
print(move_zeroes_optimal([]))

# Time: O(n), because the loop traverse every element only once
# Space: O(1), only using 2 variable as two-pointer (pos, i)