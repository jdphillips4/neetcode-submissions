class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        # subsequence = choose chars in order from s to match t
        # can store first val and then see interchangeable parts as go thru
        # like LCS, have string and target as dimensions
        # use backtracking w cache O(n*m)
        # if find match, match or skip (i+1, j+1) or (i+1, j)
        cache = {}
        def dfs(i, j): # i points to s, j to target
            if j == len(t):
                return 1
            if i == len(s): # reached end of i wout end of j
                return 0
            if (i, j) in cache:
                return cache[(i, j)]
            if s[i] == t[j]: # found match, use or skip
                cache[(i, j)] = dfs(i + 1, j + 1)  + dfs(i + 1, j)
            else: # no match just skip
                cache[(i, j)] = dfs(i + 1, j)
            return cache[(i, j)]
        return dfs(0, 0)
        # O(n*m) cached dfs if match use or skip so cache = dfs(i+1,j+1) + dfs(i+1,j), exceeds time limit
