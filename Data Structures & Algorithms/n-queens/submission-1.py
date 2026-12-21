class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board = [["."]*n for i in range(n)]
        res = []
        cols = set()
        posDiag = set() # / store (r+c)
        negDiag = set() # \ store (r-c)

        # go by which position in row while using sets as consraints
        def backtrack(r):
            # base case r = n
            if r == n: 
                # append board to res, board is 2D arr must be string
                copy = ["".join(row) for row in board]
                res.append(copy)
            
            # column is position in row 
            for c in range(n):
                # if all conditions good, update sets, place Q, recurse, undo
                if (c not in cols and 
                    (r + c) not in posDiag and
                    (r - c) not in negDiag):
                    # update sets
                    cols.add(c)
                    posDiag.add(r + c)
                    negDiag.add(r - c)
                    # place Q
                    board[r][c] = "Q"
                    # recurse to next row
                    backtrack(r + 1)
                    # undo
                    cols.remove(c)
                    posDiag.remove(r + c)
                    negDiag.remove(r - c)
                    board[r][c] = "."
        backtrack(0)
        return res
        # O(n!) time O(n^2) space
