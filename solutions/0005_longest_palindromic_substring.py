"""
Problem: 0005. Longest Palindromic Substring
Link: https://leetcode.com/problems/longest-palindromic-substring/
Difficulty: Medium | Pattern: String

Intuition:
Time could be improved.

Time Complexity: O(n^3)
Space Complexity: O(n)
"""

class Solution:
    def longestPalindrome(self, s: str) -> str:
        w = len(s)
        len_s = len(s)
        if len_s == 0: return s
        
        while w != 0:
            for i in range(len_s-w+1):
                reverse_s = s[i:w+i]
                reverse_s = reverse_s[::-1]
                is_palindrome = s[i:w+i] == reverse_s
                if is_palindrome: return s[i:w+i]
            w -= 1
