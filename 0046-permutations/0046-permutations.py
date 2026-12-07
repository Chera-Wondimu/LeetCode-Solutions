class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        def x (arr, start):
            if start == len(arr):
                result.append(arr[:])
                return
            for i in range(start, len(arr)):
                arr[start], arr[i] = arr[i], arr[start]
                x(arr, start + 1)
                arr[start], arr[i] = arr[i], arr[start]
        x(nums, 0)
        return result
