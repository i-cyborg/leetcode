"""
Problem: 0012. Integer to Roman
Link: https://leetcode.com/problems/integer-to-roman/
Difficulty: Medium | Pattern: Hash Table, Math, String

Intuition:
N/A

Time Complexity: O(1)
Space Complexity: O(1)
"""

class Solution:
    def intToRoman(self, num: int) -> str:
        digit = 1
        roman = ""
        roman_list = [1000, 500, 100, 50, 10, 5, 1]
        roman_hash = {}
        roman_hash[1] = "I"
        roman_hash[5] = "V"
        roman_hash[10] = "X"
        roman_hash[50] = "L"
        roman_hash[100] = "C"
        roman_hash[500] = "D"
        roman_hash[1000] = "M"
        while num != 0:
            num, r = divmod(num, 10) # num = num // 10, r = num % 10
            if r == 4:
                roman += roman_hash[5*digit]
                roman += roman_hash[1*digit]
            elif r == 9:
                roman += roman_hash[10*digit]
                roman += roman_hash[1*digit]
            else:
                r *= digit
                i = 0
                add = ""
                while r != 0 and i != len(roman_list):
                    if r >= roman_list[i]:
                        add += roman_hash[roman_list[i]]
                        r -= roman_list[i]
                    else:
                        i += 1
                roman += add[::-1]
            digit *= 10
        return roman[::-1]
            
