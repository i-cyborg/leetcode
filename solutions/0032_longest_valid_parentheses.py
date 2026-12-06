"""
Problem: 0032. Longest Valid Parentheses
Link: https://leetcode.com/problems/longest-valid-parentheses/
Difficulty: Hard | Pattern: Dynamic Programming, Stack

Intuition:
Use stack and keep track of the last unmatched index.

Time Complexity: O(n)
Space Complexity: O(n)
"""
class Solution:
    def longestValidParentheses(self, s: str) -> int:
        ans = 0
        stack = [-1]

        for i, char in enumerate(s):
            if char == "(":
                stack.append(i)
            else:
                stack.pop()
                if not stack:
                    stack.append(i)
                else:
                    # stack top is the last unclosed parenthesis
                    ans = max(ans, i - stack[-1])

        return ans

