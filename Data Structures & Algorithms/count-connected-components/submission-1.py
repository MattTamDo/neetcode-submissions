

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # implement a visited set, count set to 0.  
        visited=set()
        count=0
        #construct a graph first:
        graph= {i:[] for i in range(n)}
        for a,b in edges:
            graph[a].append(b)
            graph[b].append(a)
        # use DFS to traverse
        def dfs(node):
            nonlocal count
        #base case: if the node is none -> return 0
            if node is None: 
                return 0
        # add current node to the visited set
            visited.add(node)
        # find if neighbors of the current node exist
            for neighbor in graph[node]:
                if neighbor not in visited:
                   visited.add(neighbor) 
                   dfs(neighbor)
        # return count
            return count
        # create a for loop from 0-n-1 nodes; if this node is not in visited -> DFS -> else skip them
        for i in range(n):
            if i not in visited:
               count+=1
               dfs(i)
            else:
                continue
        return count

        
