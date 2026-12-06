"""
Problem: 0008. String to Integer (atoi)
Link: https://leetcode.com/problems/string-to-integer-atoi/
Difficulty: Medium | Pattern: String

Intuition:
N/A

Time Complexity: O(n)
Space Complexity: O(1)
"""

class Solution:
    def myAtoi(self, s: str) -> int:
        i = 0
        out = 0
        sign = 1
        n = len(s)
        # skip whitespaces and check +/- sign
        while i < n and (ord(s[i]) == 32 or ord(s[i]) == 43 or ord(s[i]) == 45):
            if ord(s[i]) == 45: 
                sign = -1
                i += 1
                break
            elif ord(s[i]) == 43:
                i += 1
                break
            i += 1

        # convert unicode to dec
        while i < n and ord(s[i]) >= 48 and ord(s[i]) <= 59: 
                out *= 10
                out += (ord(s[i]) - 48)
                i += 1
        
        # sign
        out *= sign

        # rounding
        if out > (2**31)-1:
            return (2**31)-1
        elif out < (-2**31):
            return (-2**31)
        else:
            return out
