"""
Problem: 0020. Valid Parentheses
Link: https://leetcode.com/problems/valid-parentheses/
Difficulty: Easy | Pattern: Stack

Intuition:
Best problem ever

Time Complexity: O(n)
Space Complexity: O(n)
"""

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        n = len(s)
        for i in range(n):
            if s[i] == "(":
                stack.append(")")
            elif s[i] == "[":
                stack.append("]")
            elif s[i] == "{":
                stack.append("}")
            elif len(stack) != 0:
                if s[i] == stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                return False
        if len(stack) != 0:
            return False
        return True
