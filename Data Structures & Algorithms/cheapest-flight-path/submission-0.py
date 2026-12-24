class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        dist = [float("inf")] * n
        dist[src] = 0
        for _ in range(k + 1):
            next = dist.copy()
            for u, v, w in flights:
                if next[v] > dist[u] + w:
                    next[v] = dist[u] + w
            dist = next
        return dist[dst] if dist[dst] < float("inf") else -1