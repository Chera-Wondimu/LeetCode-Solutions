class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        street = list(hamsters)
        n = len(street)
        ans = 0
        for i in range(n):
            if street[i] == 'H':
                if i > 0 and street[i - 1] == 'B':
                    continue
                if i + 1 < n and street[i + 1] == '.':
                    street[i + 1] = 'B'
                    ans += 1
                elif i > 0 and street[i - 1] == '.':
                    street[i - 1] = 'B'
                    ans += 1
                else:
                    return -1
        return ans
