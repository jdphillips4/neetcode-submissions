class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # maximum jump length, so can jump less
        # decisons: jump 1 to nums[i] spaces ahead
        # lots of overlap of how to get to a position
        # brute force O(n^n), cached is n^2, greedy O(n)
        # can go backwards (bottom up) and store dp[2] = false is end cant be reached form index 2 and go back to i=0
        
        # Greedy O(n): start at end and go back, if i-1 can reach end move goal post back
        # 

        goal = len(nums) - 1 # goal index
        for i in range(len(nums) - 2, -1, -1): 
            if nums[i] >= goal - i:
                goal = i
        return True if goal == 0 else False
