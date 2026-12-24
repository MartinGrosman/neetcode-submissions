class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        n = len(grid)
        pos = [0] * (n * n)
        for r in range(n):
            for c in range(n):
                pos[grid[r][c]] = (r, c)
        parent = list(range(n * n))
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        for t, (r, c) in enumerate(pos):
            for nr, nc in ((r+1, c), (r-1, c), (r, c+1), (r, c-1)):
                if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] <= t:
                    parent[find(nr * n + nc)] = find(r * n + c)
                if find(0) == find(n * n - 1):
                    return t