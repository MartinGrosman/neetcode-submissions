class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        dist = [float("inf")] * n
        dist[0] = 0
        out = set(range(n))
        cost = 0
        while out:
            i = min(out, key=lambda j: dist[j])
            out.remove(i)
            cost += dist[i]
            x, y = points[i]
            for j in out:
                d = abs(x - points[j][0]) + abs(y - points[j][1])
                if d < dist[j]:
                    dist[j] = d
        return cost