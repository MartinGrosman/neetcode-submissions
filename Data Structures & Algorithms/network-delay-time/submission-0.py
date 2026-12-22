from collections import defaultdict
import heapq
class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        dist = {node: float("inf") for node in range(1, n + 1)}
        dist[k] = 0
        heap = [(0, k)]
        graph = defaultdict(list)
        for u, v, w in times:
            graph[u].append((v, w))
        while heap:
            d, u = heapq.heappop(heap)
            if d > dist[u]:
                continue
            for v, w in graph[u]:
                if dist[v] > d + w:
                    dist[v] = d + w
                    heapq.heappush(heap, (d + w, v))
        res = max(dist.values())
        return res if res < float("inf") else -1