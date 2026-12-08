# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        q = deque()
        q.append(root)
        output = []
        rev = True
        while q:
            l = []
            for i in range(len(q)):
                n = q.popleft()
                l.append(n.val)
                if n.right:
                    q.append(n.right)
                if n.left:
                    q.append(n.left)
            if rev:
                l.reverse()
            rev = not rev
            output.append(l)
        return output
        