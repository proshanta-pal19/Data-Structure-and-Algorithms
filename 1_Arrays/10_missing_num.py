# Given an array with distinct integers range between 0 to n. The array represents a permutation of the integers from 0 to n with one element missing. Find the missing element in the array.

'''
Pseudocode: (brute)
FUNCTION missing_num_brute(arr):
    FOR i from 0 to size of arr:
        SET found to False
        FOR value from 0 to (size of arr - 1):
            IF value == i:
                SET found to True
                BREAK
        IF found is False:
            RETURN i
    RETURN -1
'''

from typing import List

def missing_num_brute(arr: List[int]) -> int:
    for i in range(0, len(arr)+1):
        found: bool = False

        for value in arr:
            if value == i:
                found = True
                break

        if not found:
            return i
    return -1

print(missing_num_brute([3, 2, 0, 4]))
print(missing_num_brute([3, 2, 4, 1]))
print(missing_num_brute([0, 1]))
print(missing_num_brute([0]))
print(missing_num_brute([]))

# Time: O(n*n), because the outer loop runs for n elements from 0 and for each check the inner loop may runs all n array elements
# Space: O(1), only using 1 variable except loop variables (found)


'''
Pseudocode: (better)
FUNCTION missing_num_better(arr):
    SORT the arr in-place in ASC order
    FOR i from 0 to (size of arr - 1):
        IF arr[i] != i:
            RETURN i
    RETURN size of arr
'''

def missing_num_better(arr: List[int]) -> int:
    arr.sort()

    for i in range(0, len(arr)):
        if arr[i] != i:
            return i

    return len(arr)

print(missing_num_better([3, 2, 0, 4]))
print(missing_num_better([3, 2, 4, 1]))
print(missing_num_better([0, 1]))
print(missing_num_better([0]))
print(missing_num_better([]))

# Time: O(nlogn), sorting the array requires n*logn operations, while iterating all array elements require n operations. So O(nlogn) + O(n) ~ O(nlogn)
# Space: O(1), because no extra space is used


'''
Pseudocode: (optimal)
FUNCTION missing_num_optimal(arr):
    SET n to size of arr
    SET expected_sum to (n * (n+1)) / 2 
    SET actual_sum to 0

    FOR EACH value in arr:
        UPDATE actual_sum to actual_sum + value

    RETURN expected_sum -actual_sum 
'''

def missing_num_optimal(arr: List[int]) -> int:
    n = len(arr)
    expected_sum: int = n * (n + 1) // 2
    actual_sum: int = 0

    for value in arr:
        actual_sum += value

    return expected_sum - actual_sum

print(missing_num_optimal([3, 2, 0, 4]))
print(missing_num_optimal([3, 2, 4, 1]))
print(missing_num_optimal([0, 1]))
print(missing_num_optimal([0]))
print(missing_num_optimal([]))

# Time: O(n), because the loop add all the elements of the array
# Space: O(1), only using 3 variables except loop variable (n, expected_sum, actual_sum)