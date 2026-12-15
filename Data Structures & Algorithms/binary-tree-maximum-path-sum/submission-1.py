# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        max_sum=-float("inf")
# use dfs to explore every node
        def dfs(node):
            nonlocal max_sum
# if node is None -> return 0
            if node is None:
                return 0
# get the max sum for the left branch at current node ( skip negative contributions)
            left_gain=max(0, dfs(node.left))
# same for the right branch
            right_gain=max(0,dfs(node.right))
#update the max_sum ( may include both branch)
            max_sum=max(node.val+left_gain+right_gain, max_sum)
# return max sum at current node to its parent ( at most one branch)
            return max(node.val+left_gain,node.val+right_gain)
        dfs(root)
#return global max_sum variable
        return max_sum
        
        






