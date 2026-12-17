class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # unbounded knapsack problem
        # use any number of a coin, must total to amount
        # total number of ways to reach amount, order doesnt matter

        # need to avoid duplicates
        # rules on decsisions 
        # only need row below in grid so can have O(n) space
        # start bottom right go across first
        
        dp = [0] * (amount + 1) # store bottom row of possible targets
        #dp[0] = 1

        for i in range(len(coins) - 1, -1, -1): # need to go backward thru coins
            nextDP = [0] * (amount + 1)
            nextDP[0] = 1
            for target in range(1, amount + 1):
                # use coin or dont use coin
                nextDP[target] = nextDP[target - coins[i]] + dp[target]
            dp = nextDP
        
        return dp[amount]
        # O(n*m) time (grid)
        # O(n) space (only store 1 layer)