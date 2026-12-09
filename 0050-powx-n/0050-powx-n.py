class Solution:
    def myPow(self, x: float, n: int) -> float:
        exp = -n if n < 0 else n

        result = 1.0
        while exp > 0:
            if exp & 1:
                result *= x
            x *= x
            exp >>= 1

        return 1.0 / result if n < 0 else result
