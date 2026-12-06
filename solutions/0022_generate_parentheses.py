"""
Problem: 0022. Generate Parentheses
Link: https://leetcode.com/problems/generate-parentheses/
Difficulty: Medium | Pattern: Backtracking

Intuition:
N/A

Time Complexity: O(4^n / sqrt(n))
Space Complexity: O(4^n / sqrt(n))
"""

class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        nodes = ['(']
        for i in range(1, 2*n):
            next_nodes = []
            for node in nodes:
                # append '('
                if node.count('(') < n:
                    next_nodes.append(node + '(')
                # append ')'
                if node.count(')') < node.count('('):
                    next_nodes.append(node + ')')
            nodes = next_nodes
        return nodes
                
