"""
Problem: 1961. Check If String Is a Prefix of Array
Link: https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/
Difficulty: Easy | Pattern: Array, String

Intuition:
N/A

Time Complexity: O(n)   -> len of string s
Space Complexity: O(1)
"""

class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n = len(words)
        m = len(s)
        idx = 0
        for i in range(n):
            if s.startswith(words[i], idx):
                idx += len(words[i])     # ignore the prefix
            else:
                return False
            if idx >= m:
                return True
        return False
