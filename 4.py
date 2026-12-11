from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def checkTree(self, root: Optional[TreeNode]) -> bool:
        return root.val == root.left.val + root.right.val


if __name__ == '__main__':
    root=[10,4,6]
    t = TreeNode(root[0], TreeNode(root[1]), TreeNode(root[2]))
    s = Solution()
    if s.checkTree(t):
        print('true')
    else:
        print('false')