class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        n = len(matrix[0])
        cmatrix = [row[:] for row in matrix]
        for x in range(n):
            for y in range(n):
                matrix[y][n - 1 - x] = cmatrix[x][y]