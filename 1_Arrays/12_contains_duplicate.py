# Given an integer array, return True if any value appears at least twice.

'''
Pseudocode: (brute)
FUNCTION contains_duplicate_brute(arr):
    FOR i from 0 to (size of arr - 1):
        FOR j from i+1 to (size of arr - 1):
            IF arr[i] == arr[j]:
                RETURN True
    RETURN False
'''

from typing import List, Set

def contains_duplicate_brute(arr: List[int]) -> bool:
    for i in range(0, len(arr)):
        for j in range(i+1, len(arr)):
            if arr[i] == arr[j]:
                return True
    return False

print(contains_duplicate_brute([2, 4, 5, 4, 1]))
print(contains_duplicate_brute([8, 3, 10, 7]))
print(contains_duplicate_brute([1, 0, -1, 0]))
print(contains_duplicate_brute([3, 0, -5, 5]))
print(contains_duplicate_brute([-3, -7, -5, -7]))
print(contains_duplicate_brute([5]))
print(contains_duplicate_brute([]))

# Time: O(n*n), because 2 nested loops goes through the entire array ~ roughly n*n operations
# Space: O(1), only using loop variable i, j which forgotten after checking each pair


'''
Pseudocode: (better)
FUNCTION contains_duplicate_better(arr):
    SORT the arr elements

    FOR i from 1 to (size of arr - 1):
        IF arr[i] == arr[i-1]:
            RETURN True
    RETURN False
'''

def contains_duplicate_better(arr: List[int]) -> bool:
    arr.sort()

    for i in range(1, len(arr)):
        if arr[i] == arr[i-1]:
            return True
    return False

print(contains_duplicate_better([2, 4, 5, 4, 1]))
print(contains_duplicate_better([8, 3, 10, 7]))
print(contains_duplicate_better([1, 0, -1, 0]))
print(contains_duplicate_better([3, 0, -5, 5]))
print(contains_duplicate_better([-3, -7, -5, -7]))
print(contains_duplicate_better([5]))
print(contains_duplicate_better([]))

# Time: O(n*logn), because sorts the array takes n*logn steps
# Space: O(1), sort() function sorted in place, so no copy is made.


'''
Pseudocode: (optimal) - using hash set
FUNCTION contains_duplicate_optimal(arr):
    SET seen as an empty set

    FOR value IN arr:
        IF value IN seen:
            RETURN True
        APPEND the value to seen
    RETURN False
'''

def contains_duplicate_optimal(arr: List[int]) -> bool:
    seen: Set[int] = set()

    for value in arr:
        if value in seen:
            return True
        seen.add(value)
    return False

print(contains_duplicate_optimal([2, 4, 5, 4, 1]))
print(contains_duplicate_optimal([8, 3, 10, 7]))
print(contains_duplicate_optimal([1, 0, -1, 0]))
print(contains_duplicate_optimal([3, 0, -5, 5]))
print(contains_duplicate_optimal([-3, -7, -5, -7]))
print(contains_duplicate_optimal([5]))
print(contains_duplicate_optimal([]))

# Time: O(n), because the loop traverse only once ~ rougly n steps
# Space: O(n), the set store all elements in array in worst case ~ rougly n steps