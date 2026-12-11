class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        left = [m + 1] * (n + 1)
        right = [-1] * (n + 1)
        left[0] = -1
        right[n] = m
        j = 0
        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1
            if j == m:
                break
            left[i + 1] = j
            j += 1
        if left[n] != m + 1:
            return True
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1
            if j < 0:
                break
            right[i] = j
            j -= 1
        for i in range(n):
            if left[i] + 1 < right[i + 1]:
                return True
        return False
