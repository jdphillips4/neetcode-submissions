class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        # optimal: 2D dp
        """
        # brute force 2^n decision tree:
        def backtrack(i, cur_sum):
            # base case
            if i == len(nums): 
                if cur_sum == target:
                    return 1
                else: 
                    return 0 
            # recursive case
            return (
                backtrack(i + 1, cur_sum + nums[i])
                backtrack(i + 1, cur_sum - nums[i])
            )
        
        return backtrack(0, 0)

        # add memo O(n * m)
        dp = {} # (index, cur_sum): num of ways
        def backtrack(i, cur_sum):
            # check cache
            if (i, cur_sum) in dp:
                return dp[(i, cur_sum)]
            # base case
            if i == len(nums): 
                if cur_sum == target:
                    return 1
                else: 
                    return 0 
            # recursive case
            dp[(i, cur_sum)] = (
                backtrack(i + 1, cur_sum + nums[i])
                backtrack(i + 1, cur_sum - nums[i])
            )
            return dp[(i, cur_sum)]
        return backtrack(0, 0)
        
        # now bottom up
        # starts in middle of table @0, makes a sparseley populated graph

        dp = [defaultdict(int) for _ in rnage(len(nums) + 1)]
        # defaultdict represents individual row

        dp[0][0] = 1 # (0 elements, 0 sum) -> 1 way
                        # 1 way to sum to 0 w first 0 elements
        for i in range(len(nums)): 
            for cur_sum, count in dp[i].items():# key value for hahsmap
                dp[i + 1][cur_sum + nums[i]] += count 
                dp[i + 1][cur_sum - nums[i]] += count

        return dp[len(nums)][target]
        """
        # now optimize its memory
        dp = defaultdict(int)
        dp[0] = 1 # 1 way to sum to 0 w first 0 elements
        for i in range(len(nums)): 
            next_dp = defaultdict(int)
            for cur_sum, count in dp.items():# key value for hahsmap
                next_dp[cur_sum + nums[i]] += count 
                next_dp[cur_sum - nums[i]] += count
            dp = next_dp
        return dp[target]
    # each row contains range of possible sums and # ways to reach them
    # each row represents the index (using 1st value then 2nd, etc. ) 

    # O(len(nums) * sum all elements) time; O(sum all elements) space 
    # dp.items() = cur_sum, count; next_dp[cu_sum +/- nums[i]] += count







