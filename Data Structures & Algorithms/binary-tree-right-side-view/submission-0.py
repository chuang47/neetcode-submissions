# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        to_look = deque([root])
        res = []
        while to_look:
            res.append(to_look[-1].val)
            for i in range(len(to_look)):
                node = to_look.popleft()
                if node.left: to_look.append(node.left)
                if node.right: to_look.append(node.right)
        return res
