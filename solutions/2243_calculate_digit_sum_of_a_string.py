"""
Problem: 2243. Calculate Digit Sum of a String
Link: https://leetcode.com/problems/calculate-digit-sum-of-a-string/
Difficulty: Easy | Pattern: String

Intuition:
N/A

Time Complexity: O(N)   N -> length of the string s
Space Complexity: O(N)
"""

class Solution:
    def digitSum(self, s: str, k: int) -> str:
        while len(s) > k:
            n = len(s)
            str_sum = 0
            new_str = ""
            count = 0
            for i in range(n):
                str_sum += int(s[i])
                count += 1
                if count == k:
                    new_str += str(str_sum)
                    str_sum = 0
                    count = 0
            # adding remaining digits with len less than k
            if count != 0:
                new_str += str(str_sum)
            s = new_str
        return s


