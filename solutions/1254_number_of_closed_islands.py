"""
Problem: 1254. Number of Closed Islands
Link: https://leetcode.com/problems/number-of-closed-islands/
Difficulty: Medium | Pattern: DFS

Intuition:
N/A

Time Complexity: O(n * m)   n, m -> rows, columns
Space Complexity: O(n * m)
"""

class Solution:
    def closedIsland(self, grid: list[list[int]]) -> int:
        n = len(grid)       # num of rows
        m = len(grid[0])    # num of columns
        count = 0
        # if 0 on border, paint all the connected 0's to 1's.
        for i in range(n):
            for j in range(m):
                # check top and bottom rows, left and right columns
                if i == 0 or i == n-1 or j == 0 or j == m-1:
                    if grid[i][j] == 0:
                        stack = [(i, j)]
                        while len(stack) != 0:
                            y, x = stack.pop()
                            grid[y][x] = 1
                            if x+1 != m and grid[y][x+1] == 0:
                                stack.append((y, x+1))
                            if x-1 != -1 and grid[y][x-1] == 0:
                                stack.append((y, x-1))
                            if y+1 != n and grid[y+1][x] == 0:
                                stack.append((y+1, x))
                            if y-1 != -1 and grid[y-1][x] == 0:
                                stack.append((y-1, x))
        # count 0 in inner grid and paint all the connected ones.
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 0:
                    stack = [(i, j)]
                    while len(stack) != 0:
                        y, x = stack.pop()
                        grid[y][x] = 1
                        if x+1 != m and grid[y][x+1] == 0:
                            stack.append((y, x+1))
                        if x-1 != -1 and grid[y][x-1] == 0:
                            stack.append((y, x-1))
                        if y+1 != n and grid[y+1][x] == 0:
                            stack.append((y+1, x))
                        if y-1 != -1 and grid[y-1][x] == 0:
                            stack.append((y-1, x))
                    count += 1
        return count
                    
                    
                
