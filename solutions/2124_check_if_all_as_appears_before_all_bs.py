"""
Problem: 2124. Check if All A's Appears Before All B's
Link: https://leetcode.com/problems/check-if-all-as-appears-before-all-bs/
Difficulty: Easy | Pattern: String

Intuition:
N/A

Time Complexity: O(n)
Space Complexity: O(1)
"""

class Solution:
    def checkString(self, s: str) -> bool:
        n = len(s)
        i = 0
        while i < n and s[i] == 'a':
            i += 1
        while i < n:
            if s[i] == 'a': return False
            i += 1
        return True
