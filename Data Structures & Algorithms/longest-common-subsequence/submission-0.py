class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # what about abcd and aecb would it be ac or does one of them have to be consecutive
        # one of most popular dp problems
        # find a match, thats 1 then subproblem is on rest after that
        # if not a match, can move either one forward and leave other 
        # 2D grid, diagonal if match, right and down otherwise

        # Bottom up: start at end of each word
        # out of bounds 0
        
        # creates text2 cols, text 1 rows 
        # also adds 1 to each for 0s out of bounds
        dp = [[0 for j in range(len(text2) + 1)] for i in range(len(text1) + 1)]

        # start at bottom right
        for r in range(len(text1) - 1, -1, -1):
            for c in range(len(text2) - 1, -1, -1):
                if text1[r] == text2[c]:
                   dp[r][c] = 1 + dp[r + 1][c + 1]
                else:
                    dp[r][c] = max(dp[r + 1][c], dp[r][c + 1])
        return dp[0][0]

        # O(n*m) time and space
        # 2D dp, diagonal if match, max of r or d otherwise, start at bottom