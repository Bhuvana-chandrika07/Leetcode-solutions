from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @lru_cache(None)
        def dfs(i: int, j: int, diff: int) -> bool:
            # Base case: reached the end of both strings
            if i == n and j == m:
                return diff == 0

            # Case 1: s1[i] is a digit -> try all valid prefix numbers
            if i < n and s1[i].isdigit():
                num = 0
                for k in range(i, n):
                    if not s1[k].isdigit():
                        break
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + num):
                        return True
                return False

            # Case 2: s2[j] is a digit -> try all valid prefix numbers
            if j < m and s2[j].isdigit():
                num = 0
                for k in range(j, m):
                    if not s2[k].isdigit():
                        break
                    num = num * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - num):
                        return True
                return False

            # Case 3: Both pointers are at letters (or one string ended)
            if diff > 0:
                return j < m and dfs(i, j + 1, diff - 1)
            elif diff < 0:
                return i < n and dfs(i + 1, j, diff + 1)
            else:
                return i < n and j < m and s1[i] == s2[j] and dfs(i + 1, j + 1, 0)

        return dfs(0, 0, 0)
