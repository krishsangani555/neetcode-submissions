# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        #go through each left of root and each right of root
        #if the left and right value are same as subroot then continue until subroot is none if it is None and Root is None return True 




        def dfs(root, subRoot):

            if root is None and subRoot is None:
                return True
            elif subRoot is None:
                return False
            elif root is None:
                return False

            if root.val != subRoot.val:
                return False

            left = dfs(root.left, subRoot.left)
            right = dfs(root.right, subRoot.right)

            return left and right




        if subRoot is None:
            return True
        
        if root is None:
            return False

        if dfs(root, subRoot):
            return True

        left = self.isSubtree(root.left, subRoot)
        right = self.isSubtree(root.right, subRoot)

        return left or right




        

        

        


        