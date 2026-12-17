import numpy as np

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        a = np.array(nums, dtype=np.int64)

        def runs(x):
            D = x[1:] - x[:-1]
            cand = np.zeros(n, dtype=np.int64)
            cand[2:] = np.where(D[1:] != D[:-1], np.arange(1, n - 1), 0)
            s = np.maximum.accumulate(cand)
            return np.arange(n, dtype=np.int64) - s + 1

        L = runs(a)
        R = runs(a[::-1].copy())[::-1]

        ans = max(int(L.max()), int(L[:n - 1].max()) + 1, int(R[1:].max()) + 1)

        m = n - 2
        s = a[2:] - a[:-2]
        d = s >> 1

        ld = np.zeros(m, dtype=np.int64)
        ld[1:] = a[1:n - 2] - a[0:n - 3]
        lok = ld == d
        lok[0] = False
        left = np.where(lok, L[:m], 1)

        rd = np.zeros(m, dtype=np.int64)
        rd[:-1] = a[3:] - a[2:n - 1]
        rok = rd == d
        rok[-1] = False
        right = np.where(rok, R[2:], 1)

        t = left + right + 1
        even = (s & 1) == 0
        if even.any():
            ans = max(ans, int(t[even].max()))

        return min(ans, n)