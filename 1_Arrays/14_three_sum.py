# Given an integer array. Find all unique triplets [arr[i], arr[j], arr[k]] such that arr[i] + arr[j] + arr[k] = 0, where i, j, k are all different indices.

# The solution must not contain duplicate triplets, and it can list them in any order.

# Constraints: 3 <= arr.length <= 3000, -10^5 <= arr[i] <= 10^5

'''
Pseudocode:
FUNCTION three_sum_brute(arr):
    SET found to an empty set
    SORT the arr in asc order
    SET n to length of the arr

    FOR i from 0 to n:
        FOR j from i+1 to n:
            FOR k from j+1 to n:
                IF arr[i] + arr[j] + arr[k] == 0:
                    SET found to (arr[i], arr[j], arr[k])

    RETURN found as List
'''

from typing import List

def three_sum_brute(arr: List[int]) -> List[List[int]]:
    found = set()
    arr.sort()
    n = len(arr)

    for i in range(0, n):
        for j in range(i+1, n):
            for k in range(j+1, n):
                if arr[i] + arr[j] + arr[k] == 0:
                    found.add((arr[i], arr[j], arr[k]))

    return [list(triplet) for triplet in found]

print(three_sum_brute([-1, 0, 1, 2, -1, -4]))
print(three_sum_brute([0, 0, 0, 0, 0]))
print(three_sum_brute([2, 3, 4, 5, 6]))

# Time: O(n*n*n), because three nested loops traverse the entire array ~ takes roughly n*n*n steps
# Space: O(k), where k is the number of unique triplets stored for duplicate removal. The return answer may also contain k triplets