"""
Problem: 0029. Divide Two Integers
Link: https://leetcode.com/problems/divide-two-integers/
Difficulty: Medium | Pattern: Math, Bit Manipulation

Intuition:
N/A

Time Complexity: O(1)
Space Complexity: O(1)
"""

class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        is_negative = (dividend < 0) ^ (divisor < 0)
        dividend = abs(dividend)
        divisor = abs(divisor)
        quotient = 0
        remainder = dividend
        start = dividend.bit_length() - divisor.bit_length()
        if start < 0:
            return 0
        else:
            for i in range(start, -1, -1):
                if divisor << i <= remainder:
                    remainder -= divisor << i
                    quotient |= (1 << i)
            if is_negative:
                quotient = -quotient
            if quotient > (2**31)-1:
                return (2**31)-1
            else:
                return quotient
