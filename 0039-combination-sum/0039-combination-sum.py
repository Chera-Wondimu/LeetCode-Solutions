class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        path = []
        def solve(index, total):
            if total == target:
                result.append(path[:])
                return
            if index == len(candidates) or total > target:
                return
            path.append(candidates[index])
            solve(index, total + candidates[index])
            path.pop()
            solve(index + 1, total)
        solve(0, 0)
        return result
