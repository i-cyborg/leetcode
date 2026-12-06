"""
Problem: 0013. Roman to Integer
Link: https://leetcode.com/problems/roman-to-integer/
Difficulty: Easy | Pattern: Hash Table, Math

Intuition:
N/A

Time Complexity: O(n)
Space Complexity: O(1)
"""

class Solution:
    def romanToInt(self, s: str) -> int:
        n = len(s)
        result = 0
        roman_hash = {}
        roman_hash["I"] = 1
        roman_hash["V"] = 5
        roman_hash["X"] = 10
        roman_hash["L"] = 50
        roman_hash["C"] = 100
        roman_hash["D"] = 500
        roman_hash["M"] = 1000
        i = n-1
        while i > -1:
            if s[i] == "V" and s[i-1] == "I" and i-1 != (-1):
                result += 4
                i -= 2
            elif s[i] == "X" and s[i-1] == "I" and i-1 != (-1):
                result += 9
                i -= 2
            elif s[i] == "L" and s[i-1] == "X" and i-1 != (-1):
                result += 40
                i -= 2
            elif s[i] == "C" and s[i-1] == "X" and i-1 != (-1):
                result += 90
                i -= 2
            elif s[i] == "D" and s[i-1] == "C" and i-1 != (-1):
                result += 400
                i -= 2
            elif s[i] == "M" and s[i-1] == "C" and i-1 != (-1):
                result += 900
                i -= 2
            else:
                result += roman_hash[s[i]]
                i -= 1
        return result
