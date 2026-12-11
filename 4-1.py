from typing import Optional
class TreeNode:
     def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def checkTree(self, root: Optional[TreeNode]) -> bool:
        print(root.val)#10
        print(root.left)#<__main__.TreeNode object at 0x020C63C8>
        print(root.right)# <__main__.TreeNode object at 0x0207AA80>
        print(root.right.val+root.left.val)#  输出值为root[1]+root[2]
        
        if root.val==root.left.val+root.right.val:



            return 1
        else :
            return 0
if __name__ =='__main__':
    root=[10,4,7]
    t=TreeNode(root[0],TreeNode(root[1]),TreeNode(root[2]))
    s=Solution()
    
    if s.checkTree(t):
        print('true')
    else:
        print('false')