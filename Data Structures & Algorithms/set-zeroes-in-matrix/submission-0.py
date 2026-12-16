class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        rows, cols = len(matrix), len(matrix[0])
        zrow, zcol = set(), set()
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    zrow.add(r)
                    zcol.add(c)
        for r in range(rows):
            for c in range(cols):
                if r in zrow or c in zcol:
                    matrix[r][c] = 0