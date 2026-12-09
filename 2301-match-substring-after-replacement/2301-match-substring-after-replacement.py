class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)
        if m > n:
            return False

        allowed = [[False] * 128 for _ in range(128)]
        for old, new in mappings:
            allowed[ord(old)][ord(new)] = True

        for i in range(n - m + 1):
            matched = True
            for j in range(m):
                curr = sub[j]
                target = s[i + j]
                if curr != target and not allowed[ord(curr)][ord(target)]:
                    matched = False
                    break
            if matched:
                return True

        return False
