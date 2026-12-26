class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        # substrng of each, difference length at most 1, 1 char then the other
        # return true if s3 can be formed interleaving substring of s1 s2
        # seems like n-m doesnt matter, just split each into substrings maintaining order but alternate which string pick substring from
        # its just saying number of substrings diff at most 1 which makes sense for interleaving purposes
        # O(m*n)

        # ptr each string, but i3 = i1 + i2 since always picking from 1 of them
        # go thru deciding which string to take char from, sometimes 2 choices
        # 2^ (n +m), but caching n*m
        # both ptrs out of bouunds = true
        # strings row and col but aadd 1 extra layer

        """
        # memoization recursive solution:
        dp = {}
        # k = i + j
        def dfs(i, j):
            if i == len(s1) and j == len(s2):
                return True
            if (i, j) in dp:
                return dp[(i, j)]
            
            if i < len(s1) and s1[i] == s3[i + j] and dfs(i + 1, j):
                return True
            if j < len(s2) and s2[j] == s3[i + j] and dfs(i, j + 1):
                return True
            dp[(i, j)] = False
            return False
        return dfs(0, 0)
        """
        if len(s1) + len(s2) != len(s3):
            return False
        dp = [[False] * (len(s2) + 1) for i in range(len(s1) + 1)]
        dp[len(s1)][len(s2)] = True # bottom right true for base
        # work left then up
        for i in range(len(s1), -1, -1):
            for j in range(len(s2), -1, -1):
                if i < len(s1) and s1[i] == s3[i + j] and dp[i + 1][j]:
                    dp[i][j] = True
                if j < len(s2) and s2[j] == s3[i + j] and dp[i][j + 1]:
                    dp[i][j] = True
                # already initialized to False so if both fall thru its false
        return dp[0][0]
# O(n*m)time/space, add layer to dp, if i less then legnth and char at i matches s3[i + j] and dp[i+ 1][j] is True then can set this to True. j aswell. Start bottom right work left then up to 00
