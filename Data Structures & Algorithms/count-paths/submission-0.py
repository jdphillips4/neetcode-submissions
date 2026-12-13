class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        row = [1] * n # bottom row

        for i in range(m - 1): 
            # move to row above each time
            newRow = [1] * n
            for j in range(n - 2, -1, -1): # start at 2nd to last
                newRow[j] = newRow[j + 1] + row[j] # add right and below
            row = newRow
        return row[0]