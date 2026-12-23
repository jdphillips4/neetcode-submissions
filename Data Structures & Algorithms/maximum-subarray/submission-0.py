class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # sort, choose only positive
        # no must be contiguous
        # start at a positve, if a negative of larger magnitude skip

        # Brute force: each n, each other n, compute sum n^3
        # improve: save cursum then add as go across O(n^2)
        # ignore negative prefix like sliding window, O(n)

        # was close, but just go across and if curSum neg reset to 0 to ignore
        # keep incrementing curSUm and comparing w maxSum

        maxSum = nums[0]
        curSum = 0

        for num in nums: 
            if curSum < 0: 
                curSum = 0
            curSum += num 
            maxSum = max(maxSum, curSum)
        return maxSum
        # O(n)
