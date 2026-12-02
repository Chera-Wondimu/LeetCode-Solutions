class Solution:
    def sortEvenOdd(self, nums: list[int]) -> list[int]:
        even = sorted(nums[::2])
        odd = sorted(nums[1::2], reverse=True)

        nums[::2] = even
        nums[1::2] = odd

        return nums
