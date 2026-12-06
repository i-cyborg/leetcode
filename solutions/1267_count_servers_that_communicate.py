"""
Problem: 1267. Count Servers that Communicate
Link: https://leetcode.com/problems/count-servers-that-communicate/
Difficulty: Medium | Pattern: Array, DFS

Intuition:
N/A

Time Complexity: O(m * n)   m, n -> rows, columns
Space Complexity: O(m)
"""

class Solution:
    def countServers(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        out = 0
        row_flags = [0 for _ in range(m)]
        for i in range(m):
            row_count = 0
            for j in range(n):
                if grid[i][j] == 1:
                    row_count += 1
            if row_count >= 2:
                out += row_count
                row_flags[i] = 1
        
        for i in range(n):
            col_count = [0 for _ in range(m)]
            for j in range(m):
                if grid[j][i] == 1:
                    col_count[j] = 1
            if sum(col_count) >= 2:
                for k in range(m):
                    out += max(0, col_count[k] - row_flags[k])
        return out
