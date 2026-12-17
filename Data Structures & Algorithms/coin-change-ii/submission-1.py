class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # loop through grid starting at biggest coin
        # only store row below
        # O(nm) time O(n) space
        dp = [0] * (amount + 1)

        for i in range(len(coins) - 1, -1, -1):
            nextDP = [0] * (amount + 1)
            nextDP[0] = 1 # can use 0 of a coin to get 0 so 1 way
            for target in range(1, amount + 1):
                nextDP[target] = nextDP[target - coins[i]] + dp[target]
            dp = nextDP
        return dp[amount]