"""
Problem: 3619. Count Islands with Total Value Divisible by K
Link: https://leetcode.com/problems/count-islands-with-total-value-divisible-by-k/
Difficulty: Medium | Pattern: DFS, Union-Find, Array

Intuition:
N/A

Time Complexity: O(n * m)   n, m -> rows, columns
Space Complexity: O(n * m)
"""

class Solution:
    def countIslands(self, grid: List[List[int]], k: int) -> int:
        n = len(grid)       # num of rows
        m = len(grid[0])    # num of columns
        count = 0
        # if 0 on border, paint all the connected 0's to 1's.
        for i in range(n):
            for j in range(m):
                if grid[i][j] != 0:
                    island_sum = 0
                    stack = [(i, j)]
                    while len(stack) != 0:
                        y, x = stack.pop()
                        island_sum += grid[y][x]
                        grid[y][x] = 0
                        if x+1 != m and grid[y][x+1] != 0:
                            stack.append((y, x+1))
                        if x-1 != -1 and grid[y][x-1] != 0:
                            stack.append((y, x-1))
                        if y+1 != n and grid[y+1][x] != 0:
                            stack.append((y+1, x))
                        if y-1 != -1 and grid[y-1][x] != 0:
                            stack.append((y-1, x))
                    if island_sum % k == 0:
                        count += 1
        return count
