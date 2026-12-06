"""
Problem: 0007. Reverse Integer
Link: https://leetcode.com/problems/reverse-integer/
Difficulty: Medium | Pattern: Math

Intuition:
N/A

Time Complexity: O(1)
Space Complexity: O(1)
"""

class Solution:
    def reverse(self, x: int) -> int:
        output = 0
        negative = False
        if x < 0:
            negative = True
            x = abs(x)
        while x != 0:
            output *= 10
            output += x % 10
            x = x // 10
        if negative: output *= -1

        if output >= (-2**31) and output <= (2**31)-1:
            return output
        else:
            return 0
