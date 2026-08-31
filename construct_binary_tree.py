from typing import List, Optional
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        sz = len(preorder)
        if sz == 0:
            return None
        val = preorder[0]
        node = TreeNode(val)
        idx = 0
        print(val, idx, sz)
        print(f"preorder: {preorder}")
        print(f"inorder: {inorder}")
        while idx < sz:
            # print(idx)
            if inorder[idx] == val:
                break 
            else: 
                idx += 1 
        
        left_inorder = inorder[0: idx]
        right_inorder = inorder[idx+1:sz]

        left_preorder = preorder[1:idx+1]
        right_preorder = preorder[idx+1:sz]

        node.left = self.buildTree(left_preorder, left_inorder)
        node.right = self.buildTree(right_preorder, right_inorder)
        return node
    
if __name__ == "__main__":
    s = Solution()
    preorder = [3,9,20,15,7]
    inorder = [9,3,15,20,7]
    root = s.buildTree(preorder=preorder, inorder=inorder)
    print(root.val)