import heapq
from collections import defaultdict


class Solution:
    def maxProbability(
        self,
        n: int,
        edges: list[list[int]],
        succProb: list[float],
        start_node: int,
        end_node: int,
    ) -> float:
        graph = defaultdict(list)
        for (u, v), p in zip(edges, succProb):
            graph[u].append((v, p))
            graph[v].append((u, p))

        best_prob = [0.0] * n
        best_prob[start_node] = 1.0

        # Max-heap simulated via negative probabilities: (-prob, node)
        heap = [(-1.0, start_node)]

        while heap:
            curr_neg_prob, u = heapq.heappop(heap)
            curr_prob = -curr_neg_prob

            if u == end_node:
                return curr_prob

            # Skip stale entries if a better probability was already found
            if curr_prob < best_prob[u]:
                continue

            for v, edge_prob in graph[u]:
                next_prob = curr_prob * edge_prob
                if next_prob > best_prob[v]:
                    best_prob[v] = next_prob
                    heapq.heappush(heap, (-next_prob, v))

        return 0.0