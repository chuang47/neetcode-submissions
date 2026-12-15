# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        m = root.val

        return self.helper(root, m)

    def helper(self, root, m):

        if not root:
            return 0
        
        res = 0
        m = max(root.val, m)

        if root.val >= m:
            res += 1
        
        res += self.helper(root.left, m)
        res += self.helper(root.right, m)

        return res


        