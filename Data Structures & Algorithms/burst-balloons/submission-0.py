class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        # bursting i give values at nums i-1 *i *i+1 so its always changing
        # want to know maximum amount coins
        # out of bounds values 1
        # O(n^3) time O(n^2) space
        # backtrackin is n choices height n so n^n

        # subproblem? pop then have new arr as subproblem, need better one
        # what if pop this last. 1*this*1, then have left and right as subarrs

        nums = [1] + nums + [1]
        dp = {}

        def dfs(l, r):
            if l > r:
                return 0
            if (l, r) in dp:
                return dp[(l, r)]
            dp[(l, r)] = 0
            for i in range(l, r + 1):
                # compute num coins we could get from that
                coins = nums[l - 1] * nums[i] * nums[r + 1]
                coins += dfs(l, i - 1) + dfs(i + 1, r)
                dp[(l, r)] = max(dp[(l, r)], coins)
            return dp[(l, r)]
        return dfs(1, len(nums) - 2)