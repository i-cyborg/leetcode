"""
Problem: 0014. Longest Common Prefix
Link: https://leetcode.com/problems/longest-common-prefix/
Difficulty: Easy | Pattern: String

Intuition:
N/A
"""

class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        output = ""
        end = True
        i = 0
        n = len(strs)
        m = len(strs[0])
        min_len = min(len(s) for s in strs)
        while end and i != min_len:
            curr = strs[0][i]
            for j in range(n):
                if strs[j][i] != curr:
                    end = False
                    break
            if end:
                output += curr
                i += 1
        return output
