class Solution:
    def findPaths(self, m: int, n: int, maxMove: int, startRow: int, startColumn: int) -> int:
        MOD = 10**9 + 7
        memo = {}

        def dfs(r: int, c: int, moves: int) -> int:
            # Base Case 1: Ball is out of bounds -> 1 valid path found
            if r < 0 or r >= m or c < 0 or c >= n:
                return 1
            
            # Base Case 2: No moves left and still inside the grid
            if moves == 0:
                return 0
            
            # Return cached result if state was already visited
            if (r, c, moves) in memo:
                return memo[(r, c, moves)]
            
            # Explore all 4 adjacent cells
            paths = (
                dfs(r - 1, c, moves - 1) +
                dfs(r + 1, c, moves - 1) +
                dfs(r, c - 1, moves - 1) +
                dfs(r, c + 1, moves - 1)
            ) % MOD
            
            memo[(r, c, moves)] = paths
            return paths

        return dfs(startRow, startColumn, maxMove)
