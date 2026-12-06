"""
Problem: 3970. Shortest Path With At Most K Consecutive Identical Characters
Link: https://leetcode.com/problems/shortest-path-with-at-most-k-consecutive-identical-characters/
Difficulty: Medium | Pattern: String, Graph Theory

Intuition:
N/A
"""

import heapq
from typing import List

class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], labels: str, k: int) -> int:
        # initialize priority queue with min-heap. Each element contains (distance, node, consecutive_count)
        priority_q = []
        heapq.heappush(priority_q, (0, 0, 1))
        # matrix of lowest distances for each node and a max consecutive identical chars
        dist = [[float("inf")] * (k + 1) for _ in range(n)]
        dist[0][1] = 0
        # convert edges into adjacency list for ease
        adj = {}
        for u, v, w in edges:
            if u not in adj:
                adj[u] = []
            adj[u].append((v, w))
        # Djikstra    
        while len(priority_q) != 0:
            prio, curr, consecutive = heapq.heappop(priority_q)
            # early exit. Guaranteed to be the min
            if curr == n - 1:
                return prio
            # avoid duplicates
            if prio > dist[curr][consecutive]:
                continue
            neighbors = adj.get(curr, [])
            for near, weight in neighbors:
                # check for labels concatenation
                next_consecutive = consecutive + 1 if labels[near] == labels[curr] else 1
                # if safe explore node
                if next_consecutive <= k:
                    new_dist = prio + weight
                    if new_dist < dist[near][next_consecutive]:
                        dist[near][next_consecutive] = new_dist
                        heapq.heappush(priority_q, (new_dist, near, next_consecutive))
        min_dist = min(dist[n - 1])
        return min_dist if min_dist != float("inf") else -1
                
