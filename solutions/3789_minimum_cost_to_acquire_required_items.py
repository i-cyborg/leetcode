"""
Problem: 3789. Minimum Cost to Acquire Required Items
Link: https://leetcode.com/problems/minimum-cost-to-acquire-required-items/
Difficulty: Medium | Pattern: Math, Greedy

Intuition:
N/A

Time Complexity: O(1)
Space Complexity: O(1)
"""

class Solution:
    def minimumCost(self, cost1: int, cost2: int, costBoth: int, need1: int, need2: int) -> int:
        cost1 = min(cost1, costBoth)
        cost2 = min(cost2, costBoth)

        shared = min(need1, need2)
        out = shared * min(costBoth, cost1 + cost2)

        out += (need1 - shared) * cost1
        out += (need2 - shared) * cost2

        return out
