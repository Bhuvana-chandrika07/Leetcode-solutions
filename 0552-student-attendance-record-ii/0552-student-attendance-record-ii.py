class Solution:
    def checkRecord(self, n: int) -> int:
        MOD = 1_000_000_007
        
        # dp[a][l]: ways with 'a' total absences (0 or 1)
        # and 'l' consecutive trailing lates (0, 1, or 2)
        dp = [[0] * 3 for _ in range(2)]
        dp[0][0] = 1
        
        for _ in range(n):
            nxt = [[0] * 3 for _ in range(2)]
            
            # 1. Append 'P' (Present): resets trailing 'L' count to 0
            nxt[0][0] = sum(dp[0]) % MOD
            nxt[1][0] = sum(dp[1]) % MOD
            
            # 2. Append 'L' (Late): increments trailing 'L' count (0->1, 1->2)
            nxt[0][1] = dp[0][0]
            nxt[0][2] = dp[0][1]
            nxt[1][1] = dp[1][0]
            nxt[1][2] = dp[1][1]
            
            # 3. Append 'A' (Absent): moves a=0 to a=1 and resets trailing 'L' to 0
            nxt[1][0] = (nxt[1][0] + sum(dp[0])) % MOD
            
            dp = nxt
            
        return (sum(dp[0]) + sum(dp[1])) % MOD
