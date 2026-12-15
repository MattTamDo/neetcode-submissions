from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        inf=float("inf")
        direction=[(1,0),(-1,0),(0,1),(0,-1)]
        row=len(grid)
        col=len(grid[0])
        queue=deque()
        for r in range(row):
            for c in range(col):
                if grid[r][c]==0:
                    queue.append((r,c))
        def bfs():
            level=0
            while queue:
                size=len(queue)
                level+=1
                for _ in range(size):
                    r,c=queue.popleft()
                    for dr,dc in direction:
                        nr=r+dr
                        nc=c+dc
                        if 0<=nr<row and 0<=nc<col:
                            if grid[nr][nc]==2147483647:
                                grid[nr][nc]=level
                                queue.append((nr,nc))
        bfs()
        return None
