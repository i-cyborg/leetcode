"""
Problem: 0003. Longest Substring Without Repeating Characters
Link: https://leetcode.com/problems/longest-substring-without-repeating-characters/
Difficulty: Medium | Pattern: Sliding Window

Intuition:
Code is bad
"""

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        my_set = set()
        left = 0
        right = 1
        max_len = 0
        str_len = len(s)
        while right < str_len:
            for i in range(left, right):
                if s[i] not in my_set:
                    my_set.add(s[i])
                    if len(my_set) > max_len:
                        max_len = len(my_set)
                else:
                    left += 1
                    break
            right += 1
            my_set.clear()
        for i in range(left, str_len):
            if s[i] not in my_set:
                my_set.add(s[i])
                if len(my_set) > max_len:
                    max_len = len(my_set)
        return max_len

# no hints, took days..
