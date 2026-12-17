
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        pre = [1] * n
        suf = [1] * n

        pre_diff = [None] * n
        suf_diff = [None] * n

        for i in range(1, n):
            d = nums[i] - nums[i - 1]
            pre_diff[i] = d

            if i >= 2 and d == pre_diff[i - 1]:
                pre[i] = pre[i - 1] + 1
            else:
                pre[i] = 2

        for i in range(n - 2, -1, -1):
            d = nums[i + 1] - nums[i]
            suf_diff[i] = d

            if i + 2 < n and d == suf_diff[i + 1]:
                suf[i] = suf[i + 1] + 1
            else:
                suf[i] = 2

        ans = max(3, max(pre), max(suf))

        for i in range(n):
            if i > 0:
                ans = max(ans, pre[i - 1] + 1)

            if i + 1 < n:
                ans = max(ans, suf[i + 1] + 1)

            if 0 < i < n - 1:
                diff = nums[i + 1] - nums[i - 1]

                if diff % 2 == 0:
                    d = diff // 2

                    left = i > 1 and pre_diff[i - 1] == d
                    right = i + 2 < n and suf_diff[i + 1] == d

                    if left:
                        ans = max(ans, pre[i - 1] + 2)

                    if right:
                        ans = max(ans, suf[i + 1] + 2)

                    if left and right:
                        ans = max(
                            ans,
                            pre[i - 1] + 1 + suf[i + 1]
                        )

        return ans
