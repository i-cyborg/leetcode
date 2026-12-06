"""
Problem: 3723. Maximize Sum of Squares of Digits
Link: https://leetcode.com/problems/maximize-sum-of-squares-of-digits/
Difficulty: Medium | Pattern: Math, Greedy

Intuition:
N/A

Time Complexity: O(num)
Space Complexity: O(1)
"""

class Solution:
    def maxSumOfSquares(self, num: int, sum: int) -> str:
        n = ""
        score = 0
        if (sum > (9 * num)): return n

        for _ in range(num):
            if sum > 9:
                n += "9"
                sum -= 9
            elif sum == 0:
                n += "0"
            else:
                n += str(sum)
                sum = 0
        
        return n
