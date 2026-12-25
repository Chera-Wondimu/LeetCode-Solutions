class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        ans = set()
        for mask in range(16):
            cnt = bin(mask).count('1')
            if cnt > presses or (presses - cnt) % 2:
                continue
            bulbs = [1] * n
            for i in range(n):
                if mask & 1:
                    bulbs[i] ^= 1
                if mask & 2 and (i + 1) % 2 == 0:
                    bulbs[i] ^= 1
                if mask & 4 and (i + 1) % 2 == 1:
                    bulbs[i] ^= 1
                if mask & 8 and i % 3 == 0:
                    bulbs[i] ^= 1
            ans.add(tuple(bulbs))
        return len(ans)
