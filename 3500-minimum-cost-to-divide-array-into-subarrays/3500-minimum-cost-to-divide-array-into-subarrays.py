class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        a = [0] * (n + 1)
        b = [0] * (n + 1)

        for i in range(n):
            a[i + 1] = a[i] + nums[i]
            b[i + 1] = b[i] + cost[i]

        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            dp[i] = float('inf')

            for j in range(i, n):
                current = (
                    a[j + 1] * (b[j + 1] - b[i])
                    + k * (b[n] - b[i])
                    + dp[j + 1]
                )

                dp[i] = min(dp[i], current)

        return dp[0]
    