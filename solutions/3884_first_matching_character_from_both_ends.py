"""
Problem: 3884. First Matching Character From Both Ends
Link: https://leetcode.com/problems/first-matching-character-from-both-ends/
Difficulty: Easy | Pattern: String, Two Pointers

Intuition:
N/A

Time Complexity: O(n)
Space Complexity: O(1)
"""

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        for i in range(n):
            if s[i] == s[n - i - 1]:
                return i
        return -1
