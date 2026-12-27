class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        # . mathces any char
        # n* means 0 or more n's
        # n* means n or ""
        # add a cache once solved to optimize
        # i in s, j in p
        # if dont use *, j= j+2 shifts from char over star to next char, i stays
        # if use *, i+1, j stays
        # if = shift both
        # top down memo 
        cache = {}
        def dfs(i, j):
            if (i, j) in cache:
                return cache[(i, j)]
            if i >= len(s) and j >= len(p): 
                return True
            if j >= len(p):
                return False
            # i still could be out of bounds
            match = i < len(s) and (s[i] == p[j] or p[j] == ".")
            if (j + 1) < len(p) and p[j + 1] == "*":
                cache[(i, j)] = (dfs(i, j + 2) or         # dont use *
                                (match and dfs(i + 1, j)))       # use star
                return cache[(i, j)]
            
            if match:
                cache[(i, j)] = dfs(i + 1, j + 1)
                return cache[(i, j)]
            
            cache[(i, j)] = False
            return False
        
        return dfs(0, 0)
        # O(m*n) both