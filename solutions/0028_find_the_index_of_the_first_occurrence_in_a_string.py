"""
Problem: 0028. Find the Index of the First Occurrence in a String
Link: https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/
Difficulty: Easy | Pattern: Two Pointers, String

Intuition:
N/A

Time Complexity: O(n * m)
Space Complexity: O(1)
"""

class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        n = len(haystack)
        m = len(needle)
        for i in range(n - m + 1):
            if haystack[i] == needle[0]:
                for j in range(m):
                    if needle[j] != haystack[i+j]:
                        break
                    elif j == m-1:
                        return i
        return -1
