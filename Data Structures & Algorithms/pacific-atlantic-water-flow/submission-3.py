class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # flows height = or lower, so start form sea is >
        ROWS = len(heights)
        COLS = len(heights[0])
        pacific = set()
        atlantic = set()
        directions = [[1,0], [0,1], [-1,0], [0,-1]]
        # check if reachable by pacific, then atlanic then and them
        
        # dfs
        def dfs(r, c, visit, prevHeight):
            # fail base case
            if (r not in range(ROWS) or 
                c not in range(COLS) or 
                (r, c) in visit or 
                prevHeight > heights[r][c]):
                return
            # add to visited then recurse
            visit.add((r, c))
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                dfs(nr, nc, visit, heights[r][c])


        # rows then cols, run dfs on pacific and atlantic
        for r in range(ROWS):
            dfs(r, 0, pacific, 0)
            dfs(r, COLS - 1, atlantic, 0)
        
        for c in range(COLS):
            dfs(0, c, pacific, 0)
            dfs(ROWS - 1, c, atlantic, 0)
        # and them
        res = []
        for r in range(ROWS):
            for c in range(COLS):
                if (r, c) in pacific and (r, c) in atlantic:
                    res.append([r, c])
        return res