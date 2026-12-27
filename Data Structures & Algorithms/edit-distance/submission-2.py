class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        cache = {}
        def dfs(i, j): # i points to word1, j to word2
            if j == len(word2):
                return len(word1) - i
            if i == len(word1):
                return len(word2) - j
            if (i, j) in cache:
                return cache[(i, j)]
                
            if word1[i] == word2[j]: # found match
                cache[(i, j)] = dfs(i + 1, j + 1) 
            else: # no match 3 choices
                cache[(i, j)] = 1+min(dfs(i + 1, j), dfs(i, j+1), dfs(i+1, j+1))
            return cache[(i, j)]
        return dfs(0, 0)