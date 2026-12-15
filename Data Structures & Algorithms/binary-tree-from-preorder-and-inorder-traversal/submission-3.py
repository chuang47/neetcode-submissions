# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        idx = {v: i for i, v in enumerate(inorder)}   # value -> inorder position
        pre = 0                                        # next root in preorder

        def build(l, r):                               # builds from inorder[l..r]
            nonlocal pre
            if l > r:
                return None
            val = preorder[pre]
            pre += 1
            root = TreeNode(val)
            mid = idx[val]
            root.left = build(l, mid - 1)
            root.right = build(mid + 1, r)
            return root

        return build(0, len(inorder) - 1)
        