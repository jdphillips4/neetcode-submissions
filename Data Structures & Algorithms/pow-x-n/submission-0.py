class Solution:
    def myPow(self, x: float, n: int) -> float:
        # x*n
        # why is it not just loop through multiplying by x n times
        # negative powers
        # avoid repeated work w divide and conquer
        #O(log n)
        # use helper to recurse on n//2 to do half the work

        def helper(x, n):
            if x == 0: return 0
            if n == 0: return 1
            
            res = helper(x, n // 2)
            res = res * res
            return x * res if n % 2 else res
        
        res = helper(x, abs(n))
        return res if n >= 0 else 1 / res
