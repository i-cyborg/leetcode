"""
Problem: 1844. Replace All Digits with Characters
Link: https://leetcode.com/problems/replace-all-digits-with-characters/
Difficulty: Easy | Pattern: String

Intuition:
Convert string into integer with ord() and back to character with chr().

Time Complexity: O(n)
Space Complexity: O(n) -> because we allocate a new string to store the result
"""

class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        ans = ""
        for i in range(n):
            if i % 2 == 0:
                ans += s[i]
            else:
                ans += (chr(ord(s[i-1]) + int(s[i])))
        return ans

# no hints
