"""
Problem: 3693. Climbing Stairs II
Link: https://leetcode.com/problems/climbing-stairs-ii/
Difficulty: Easy | Pattern: Dynamic Programming, Array

Intuition:
N/A

Time Complexity: O(n)   n -> length of the costs array
Space Complexity: O(n)
"""

class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        min_cost = 0
        dp = []
        dp.append(0)
        for i in range(n):
            if len(dp) > 2:
                dp.append(min((cost + costs[i] + (3 - index)**2) for index, cost in enumerate(dp[i-2:i+1])))
            elif len(dp) > 1:
                dp.append(min((cost + costs[i] + (2 - index)**2) for index, cost in enumerate(dp[i-1:i+1])))
            else:
                dp.append(min((cost + costs[i] + (1 - index)**2) for index, cost in enumerate(dp[i:i+1])))
        return dp[-1]

# enumerate() on a sliced list doesn't consider correct indexes

