class Solution:
    def kInversePairs(self, n: int, k: int) -> int:
        MOD = 10**9 + 7
        
        # prev[j] = number of arrays for (i - 1) elements with j inverse pairs
        prev = [0] * (k + 1)
        prev[0] = 1  # Base case: 0 elements, 0 inverse pairs -> 1 way
        
        for i in range(1, n + 1):
            curr = [0] * (k + 1)
            window_sum = 0
            
            for j in range(k + 1):
                # Expand sliding window to the right
                window_sum = (window_sum + prev[j]) % MOD
                
                # Shrink sliding window from the left if window size exceeds i
                if j >= i:
                    window_sum = (window_sum - prev[j - i]) % MOD
                
                curr[j] = window_sum
                
            prev = curr
            
        return prev[k]
