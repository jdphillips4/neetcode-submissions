class Solution:
    def countBits(self, n: int) -> List[int]:
        # dp can use prev results 

        dp = [0] * (n + 1)
        offset = 1 # heighest power 2 so far
        
        for i in range(1, n + 1): # not inclusive so till n
            if offset * 2 == i:
                offset = i
            dp[i] = 1 + dp[i - offset]
        return dp