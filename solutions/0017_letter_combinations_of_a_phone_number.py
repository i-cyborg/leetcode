"""
Problem: 0017. Letter Combinations of a Phone Number
Link: https://leetcode.com/problems/letter-combinations-of-a-phone-number/
Difficulty: Medium | Pattern: Backtracking, String, Hash Table

Intuition:
Cartesian product

Time Complexity: O(n * 4^n)
Space Complexity: O(n * 4^n)
"""

import itertools

class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        digit_letters = [
            ["a", "b", "c"],        # 2
            ["d", "e", "f"],        # 3
            ["g", "h", "i"],        # 4
            ["j", "k", "l"],        # 5
            ["m", "n", "o"],        # 6
            ["p", "q", "r", "s"],   # 7
            ["t", "u", "v"],        # 8
            ["w", "x", "y", "z"]    # 9
        ]

        # unpack single digits, then cartesian product
        n = len(digits)
        single_digits = []
        for i in range(n):
            single_digits.append(digit_letters[int(digits[i]) - 2])
        product = list(itertools.product(*single_digits))
        out = []
        for combination in product:
            out.append("".join(combination))
        return out
