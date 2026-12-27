class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        # can insert, delete, replace chars word1 to make word2
        # return minimum # edits
        # similar distinct subsequences except can also add a char force match
        # always possible
        # base case: if one empty return len nonempty string
        # if match move both
        # if insert leave i but shift j
        # delete move i leave j
        # replace move i move j
        # dp right down or diag for each of these, starrt bottom right work back
        #O(n*m)

        cache = [[float("inf")]*(len(word2) + 1) for i in range(len(word1) + 1)]
        # fill bottom row and last column of base cases
        for j in range(len(word2) + 1):
            cache[len(word1)][j] = len(word2) - j
        for i in range(len(word1) + 1):
            cache[i][len(word2)] = len(word1) - i

        for i in range(len(word1) -1, -1, -1):
            for j in range(len(word2) -1, -1, -1):
                if word1[i] == word2[j]:
                    cache[i][j] = cache[i + 1][j + 1]
                else: # check all 3 directions
                    cache[i][j] = 1 + min(cache[i + 1][j], cache[i][j + 1], cache[i + 1][j + 1])
        return cache[0][0]
