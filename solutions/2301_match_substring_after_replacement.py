"""
Problem: 2301. Match Substring After Replacement
Link: https://leetcode.com/problems/match-substring-after-replacement/
Difficulty: Hard | Pattern: Array, Hash Table, String, String Matching

Intuition:
Using expression generator directly inside all() can make it faster.
"""

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        m = len(sub)
        valid_swaps = {(old, new) for old, new in mappings}     # set of tuples {(old, new)}
        for i in range(len(s) - m + 1):
            # checks mismatches for every string
            mismatches = [(c_sub, c_s) for c_sub, c_s in zip(sub, s[i:i + m]) if c_sub != c_s]   
            if all((c_sub, c_s) in valid_swaps for c_sub, c_s in mismatches):
                return True
        return False
