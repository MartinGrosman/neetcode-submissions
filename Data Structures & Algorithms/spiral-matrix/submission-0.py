class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        rows, cols = len(matrix), len(matrix[0])
        res = []
        visit = set()
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        r = c = d = 0
        while len(res) < rows * cols:
            res.append(matrix[r][c])
            visit.add((r, c))
            nr, nc = r + directions[d][0], c + directions[d][1]
            if not (0 <= nr < rows and 0 <= nc < cols) or (nr, nc) in visit:
                d = (d + 1) % 4
                nr, nc = r + directions[d][0], c + directions[d][1]
            r, c = nr, nc
        return res