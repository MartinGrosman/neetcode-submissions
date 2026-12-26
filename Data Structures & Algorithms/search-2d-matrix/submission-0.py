class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])
        L, R = 0, rows * cols - 1
        while L <= R:
            M = (L + R) // 2
            row, col = M // cols, M % cols
            val = matrix[row][col]
            if target == val:
                return True
            elif target < val:
                R = M - 1
            else:
                L = M + 1
        return False