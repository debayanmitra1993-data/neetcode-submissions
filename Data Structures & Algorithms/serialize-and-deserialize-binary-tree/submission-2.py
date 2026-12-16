# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        lst = []
        self.treetraversal(root, lst)
        return ".".join(lst)
    
    def treetraversal(self, node, lst):
        if node is None:
            lst.append("N")
            return

        lst.append(str(node.val))
        self.treetraversal(node.left, lst)
        self.treetraversal(node.right, lst)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        lst = data.split(".")
        if len(lst) == 1:
            return None
        
        curridxlst = [0]
        return self.recursivedecode(lst, curridxlst)
    
    def recursivedecode(self, lst, curridxlst):
        curridx = curridxlst[0]
        if curridx > len(lst) - 1:
            return None
        
        if lst[curridx] == "N":
            curridx += 1
            curridxlst[0] = curridx
            return None
        
        nodeval = int(lst[curridx])
        node = TreeNode(nodeval)
        curridx += 1
        curridxlst[0] = curridx

        node.left = self.recursivedecode(lst, curridxlst)
        node.right = self.recursivedecode(lst, curridxlst)
        return node