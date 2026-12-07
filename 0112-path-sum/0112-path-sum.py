

class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        if root is None:
            return False
        if root.left is None and root.right is None:
            return root.val == targetSum
        ans = targetSum - root.val
        return (
            self.hasPathSum(root.left, ans) or
            self.hasPathSum(root.right, ans)
        )
