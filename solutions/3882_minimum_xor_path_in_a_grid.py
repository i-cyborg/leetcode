"""
Problem: 3882. Minimum XOR Path in a Grid
Link: https://leetcode.com/problems/minimum-xor-path-in-a-grid/
Difficulty: Medium | Pattern: Dynamic Programming, Array, Bit Manipulation

Intuition:
N/A
"""

class Solution:
    def minCost(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        xor = [[set() for _ in range(n)] for _ in range(m)]
        xor[0][0].add(grid[0][0])
        for i in range(m):
            for j in range(n):
                if i == 0 and j != 0:
                    for val in xor[i][j - 1]:
                        xor[i][j].add(grid[i][j] ^ val)
                elif j == 0 and i != 0:
                    for val in xor[i-1][j]:
                        xor[i][j].add(grid[i][j] ^ val)
                elif i != 0 and j != 0:
                    for val in xor[i - 1][j]:
                        xor[i][j].add(grid[i][j] ^ val)
                    for val in xor[i][j - 1]:
                        xor[i][j].add(grid[i][j] ^ val)
        return min(xor[m-1][n-1])                    
