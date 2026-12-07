"""
Problem: 2086. Minimum Number of Food Buckets to Feed the Hamsters
Link: https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/
Difficulty: Medium | Pattern: Greedy, String, Dynamic Programming

Intuition:
Solution is currently very slow because of slicing the string when replacing "." with "b".

Time Complexity: O(n^2)
Space Complexity: O(1)
"""

class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        hamsters = "H" + hamsters + "H"
        n = len(hamsters)
        count = 0
        for i in range(1, n-1):
            if hamsters[i] == "H" and hamsters[i-1] != "b":     # skips hamster if already fed
                if hamsters[i+1] == ".":
                    count += 1  
                    hamsters = hamsters[:i+1] + "b" + hamsters[i+1 + 1:]
                elif hamsters[i-1] == ".":
                    hamsters = hamsters[:i-1] + "b" + hamsters[i-1 + 1:]
                    count += 1
                elif hamsters[i-1] == "H" and hamsters[i+1] == "H":
                    return -1
        return count

# used hints(not so helpful), then bruteforced it
