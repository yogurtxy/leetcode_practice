# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

from typing import Optional
class Solution:
  
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node == None:
            return None 
        visited = {}
        visited = self.traverse(node, visited)

        return visited[node] 

    def traverse(self, node, visited):
        if node == None:
            return visited
        if node in visited:
            return visited
        clone_node = Node(node.val, [])
        visited[node] = clone_node
        neighbors = node.neighbors

        print(node.val, [n.val for n in visited.keys()], [neig.val for neig in neighbors])

        for neig in neighbors:
            # print(node.val, neig.val)
            if neig not in visited:
                # clone_neig = Node(neig.val, [])
                visited = self.traverse(neig, visited)
            visited[node].neighbors.append(visited[neig]) 
                # visited[neig] = clone_neig

        return visited
        
if __name__ == "__main__":
    s = Solution()
    node1 = Node(1, [])
    node2 = Node(2, [])
    node3 = Node(3, [])
    node4 = Node(4, [])
    node1.neighbors.append(node2)
    node1.neighbors.append(node4)
    node2.neighbors.append(node1)
    node2.neighbors.append(node3)
    node3.neighbors.append(node2)
    node3.neighbors.append(node4)
    node4.neighbors.append(node1)
    node4.neighbors.append(node3)

    clone_node = s.cloneGraph(node=node1)
        
    print(clone_node.val, len(clone_node.neighbors))