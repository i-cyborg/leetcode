"""
Problem: 1203. Sort Items by Groups Respecting Dependencies
Link: https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/
Difficulty: Hard | Pattern: Graph, Topological Sort

Intuition:
N/A

Time Complexity: O(n + E)
Space Complexity: O(n + E)
"""

class Solution:
    def topological_sort(self, n: int, items_DAG: dict) -> list:
        state = [0] * n  # 0: not visited, 1: visiting, 2: explored
        order = []

        def dfs(u: int) -> bool:
            state[u] = 1
            for v in items_DAG[u]:
                if state[v] == 1 or (state[v] == 0 and not dfs(v)):
                    return False # cycle found
            state[u] = 2
            order.append(u)
            return True

        for i in range(n):
            if state[i] == 0 and not dfs(i):
                return []

        return order[::-1]

    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        group_graph = defaultdict(set)
        items_DAG = defaultdict(list)
        group_DAG = defaultdict(list)
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
        # DAG implementation: node -> predecessors
        for i in range(n):
            for prev in beforeItems[i]:
                items_DAG[prev].append(i)
                if group[prev] != group[i]:
                    group_DAG[group[prev]].append(group[i])
        sorted_item_DAG = self.topological_sort(n, items_DAG)
        sorted_group_DAG = self.topological_sort(m, group_DAG)
        if not sorted_item_DAG or not sorted_group_DAG:
            return []
        items_by_group = defaultdict(list)
        for i in sorted_item_DAG:
            items_by_group[group[i]].append(i)
        result = []
        for g in sorted_group_DAG:
            result.extend(items_by_group[g])
        return result

