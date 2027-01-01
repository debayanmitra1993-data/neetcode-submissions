"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children
"""

class Solution:
    def postorder(self, root: 'Node') -> List[int]:
        output = []
        self.pot(output, root)
        return output
    
    def pot(self, output, node):
        if node is None:
            return
        for childnode in node.children:
            self.pot(output, childnode)
        output.append(node.val)