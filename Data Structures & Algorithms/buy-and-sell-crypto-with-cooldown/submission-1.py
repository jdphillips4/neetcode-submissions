class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # after sell, cant buy next day
        # only own 1 at a time
        # like buy and sell stock except can buy multple times w cooldown
        # sell here, whats the most you can get out of i + 2 region



        # State: Buying or Selling?
        # If Buy -> i + 1
        # If Sell -> i + 2

        dp = {} # key = (i, buying) val = max_profit

        def dfs(i, buying):
            # out of bounds
            if i >= len(prices):
                return 0
            # in cache
            if (i, buying) in dp:
                return dp[(i, buying)]
            # buy or sell: max choice with cooldown
            cooldown = dfs(i + 1, buying)
            if buying:
                # no longer buying next state so buy = false
                buy = dfs(i + 1, False) - prices[i]
                dp[(i, buying)] = max(buy, cooldown)
            else:
                sell = dfs(i + 2, True) + prices[i] # auto cooldown skips
                dp[(i, buying)] = max(sell, cooldown)
            return dp[(i, buying)]
        
        return dfs(0, True)

