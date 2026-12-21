from typing import List

class Solution:
    def updateMatrix(self, mat: List[List[int]]) -> List[List[int]]:
        m, n = len(mat), len(mat[0])
        INF = m + n  # Maximum possible distance in the grid

        # Initialize non-zero cells to INF
        for r in range(m):
            for c in range(n):
                if mat[r][c] != 0:
                    mat[r][c] = INF

        # Pass 1: Top-Left to Bottom-Right
        for r in range(m):
            for c in range(n):
                if mat[r][c] > 0:
                    if r > 0:
                        mat[r][c] = min(mat[r][c], mat[r - 1][c] + 1)
                    if c > 0:
                        mat[r][c] = min(mat[r][c], mat[r][c - 1] + 1)

        # Pass 2: Bottom-Right to Top-Left
        for r in range(m - 1, -1, -1):
            for c in range(n - 1, -1, -1):
                if mat[r][c] > 0:
                    if r < m - 1:
                        mat[r][c] = min(mat[r][c], mat[r + 1][c] + 1)
                    if c < n - 1:
                        mat[r][c] = min(mat[r][c], mat[r][c + 1] + 1)

        return mat
