"""
Problem: 3561. Resulting String After Adjacent Removals
Link: https://leetcode.com/problems/resulting-string-after-adjacent-removals/
Difficulty: Medium | Pattern: String, Stack

Intuition:
Similar to the problem of parentheses matching. 

Time Complexity: O(n)
Space Complexity: O(n)
"""

class Solution:
    def resultingString(self, s: str) -> str:
        has_pairs = True
        stack = []
        for c in s:
            if len(stack) > 0 and abs(ord(stack[-1]) - ord(c)) in (1, 25):  # 25 is distance between 'a' and 'z'
                stack.pop()
            else:
                stack.append(c)
        return "".join(stack)


