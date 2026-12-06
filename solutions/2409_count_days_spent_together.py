"""
Problem: 2409. Count Days Spent Together
Link: https://leetcode.com/problems/count-days-spent-together/
Difficulty: Easy | Pattern: Math, String

Intuition:
N/A

Time Complexity: O(1)
Space Complexity: O(1)
"""

class Solution:
    def countDaysTogether(self, arriveAlice: str, leaveAlice: str, arriveBob: str, leaveBob: str) -> int:
        month_days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        
        # convert str in integers
        a_arrive, a_leave, b_arrive, b_leave = [], [], [], []
        a_arrive.append(int(arriveAlice[0:2]))
        a_arrive.append(int(arriveAlice[3:5]))
        a_leave.append(int(leaveAlice[0:2]))
        a_leave.append(int(leaveAlice[3:5]))
        b_arrive.append(int(arriveBob[0:2]))
        b_arrive.append(int(arriveBob[3:5]))
        b_leave.append(int(leaveBob[0:2]))
        b_leave.append(int(leaveBob[3:5]))

        start = []
        end = []
        # select latest arrival
        if a_arrive[0] == b_arrive[0]:
            start.append(a_arrive[0])
            start.append(max(a_arrive[1], b_arrive[1]))
        elif a_arrive[0] > b_arrive[0]:
            start.append(a_arrive[0])
            start.append(a_arrive[1])
        else:
            start.append(b_arrive[0])
            start.append(b_arrive[1])

        # select earliest departure
        if a_leave[0] == b_leave[0]:
            end.append(a_leave[0])
            end.append(min(a_leave[1], b_leave[1]))
        elif a_leave[0] > b_leave[0]:
            end.append(b_leave[0])
            end.append(b_leave[1])
        else:
            end.append(a_leave[0])
            end.append(a_leave[1])

        # calculate difference between end and start
        if start[0] > end[0]:
            return 0
        elif start[0] == end[0]:
            return max(0, (end[1] - start[1] + 1))
        else:
            mm_diff = end[0] - start[0] - 1
            days = month_days[start[0] - 1] - start[1] + 1
            for i in range(mm_diff):
                days += month_days[start[0] + i]
            days += end[1]
            return days

# no hints, pls work


        
