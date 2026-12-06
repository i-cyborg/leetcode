"""
Problem: 3360. Stone Removal Game
Link: https://leetcode.com/problems/stone-removal-game/
Difficulty: Easy | Pattern: Math

Intuition:
N/A

Time Complexity: O(1)
Space Complexity: O(1)
"""

class Solution:
    def canAliceWin(self, n: int) -> bool:
        step = 0
        _sum = 0
        while _sum < n:
            _sum += max(1, 10 - step)
            if n - _sum >= 0:
                step += 1
            else:
                break
        if step % 2 != 0:
            return True
        else:
            return False
