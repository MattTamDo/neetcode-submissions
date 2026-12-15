class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        """
        #2 conditions:
        #connected: every node must be reachable from every other node
        #no cycle
        """
        if len(edges) != n - 1:
            return False
        visited=set()
        #construct graph
        graph={key:[] for key in range(n)}
        for a,b in edges:
            graph[a].append(b)
            graph[b].append(a)
        def dfs(node):
            visited.add(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    dfs(neighbor)
        dfs(0)
        if len(visited)==n:
            return True
        return False

        """
        #using dfs to explore every node with parent node to detect a cycle
        def dfs(node,parent):
        #add the current node to the visited set
            visited.add(node)
        # recursive call
            for neighbor in graph[node]:
                # if neighbor is parent -> skip it
                if neighbor==parent:
                    continue
                #if a node has been seen but not a parent -> cycle -> return false    
                if neighbor in visited and neighbor!=parent:
                    return False
                if not dfs(neighbor,node):
                    return False   
            return True
            #check whether all nodes have been visited
        if dfs(0,-1) and len(visited)==n:
            return True
        return False
        """


        