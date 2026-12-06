"""
Problem: 3963. Create Grid With Exactly One Path
Link: https://leetcode.com/problems/create-grid-with-exactly-one-path/
Difficulty: Easy | Pattern:

Intuition:
N/A
"""

class Solution:
    def createGrid(self, m: int, n: int) -> list[str]:
        grid = ["" for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if i == 0:
                    grid[i] += "."
                elif j == n-1:
                    grid[i] += "."
                else:
                    grid[i] += "#"
        return grid
                
