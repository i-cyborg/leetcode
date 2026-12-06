"""
Problem: 3863. Minimum Operations to Sort a String
Link: https://leetcode.com/problems/minimum-operations-to-sort-a-string/
Difficulty: Medium | Pattern: String

Intuition:
N/A

Time Complexity: O(n log n)
Space Complexity: O(n)
"""

class Solution:
    def minOperations(self, s: str) -> int:
        unicode_s = [ord(char) for char in s]
        n = len(unicode_s)
        if unicode_s == sorted(unicode_s): return 0
        mn = min(unicode_s)
        mn_pos = unicode_s.index(mn)
        mx = max(unicode_s)  
        mx_pos = n - 1 - unicode_s[::-1].index(mx)  # search for index starting at back of list

        if mn_pos == 0 or mx_pos == (n-1):
            return 1
        elif n == 2:
            return -1
        elif mx_pos == 0 and mn_pos == (n-1):
            return 3
        else:
            return 2

# hints, very helpful
