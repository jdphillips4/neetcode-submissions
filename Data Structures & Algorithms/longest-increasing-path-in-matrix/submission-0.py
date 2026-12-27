class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        # bfs starting at each position, strictly increasing
        # may be apart of a previous path so could use dp
        # could also look for strictly increasing and also look behind for tail
        # store result of each starting position in a cache same dimensions grid
        # can we move here? is there stored value?
        # O(n * m) time space
        ROWS = len(matrix)
        COLS = len(matrix[0])
        dp = {} # (r, c) -> LIP
        # should fill dp for r, c
        def dfs(r, c, prevVal): # need prevVal to track LIP
            # first check out of bounds or not increasing
            if (r not in range(ROWS) or c not in range(COLS) or 
                matrix[r][c] <= prevVal):
                    return 0
            if (r, c) in dp: # visited
                return dp[(r, c)]
            # for each direction if possible explore it and update dp
            res = 1
            res = max(res, 1 + dfs(r + 1, c, matrix[r][c]))
            res = max(res, 1 + dfs(r - 1, c, matrix[r][c]))
            res = max(res, 1 + dfs(r, c + 1, matrix[r][c]))
            res = max(res, 1 + dfs(r, c - 1, matrix[r][c]))
            dp[(r, c)] = res
            return res
        
        
        maxPath = 1
        for r in range(ROWS):
            for c in range(COLS):
                maxPath = max(maxPath, dfs(r, c, -1))
        return maxPath