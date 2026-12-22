class Solution:

  def sumSubseqWidths(self, nums: list[int]) -> int:
    MOD = 10**9 + 7
    nums.sort()
    n = len(nums)

    # Precompute powers of 2 modulo MOD
    pow2 = [1] * n
    for i in range(1, n):
      pow2[i] = (pow2[i - 1] * 2) % MOD

    ans = 0
    for i in range(n):
      # Contribution as max minus contribution as min
      ans = (ans + nums[i] * (pow2[i] - pow2[n - 1 - i])) % MOD

    return ans
