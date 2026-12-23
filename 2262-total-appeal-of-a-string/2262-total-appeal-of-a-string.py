class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        ans = 0
        n = len(s)
        for i, c in enumerate(s):
            x = ord(c) - 97
            ans += (i - last[x]) * (n - i)
            last[x] = i
        return ans