class Solution:
    def jump(self, nums: List[int]) -> int:
        # instead of True False return minimum
        # BFS, track furthest can get from this later, move l to r + 1
        res = 0
        l = 0
        r = 0

        while r < len(nums) - 1:
            # move r to farthest to determine layer
            farthest = 0
            for i in range(l, r + 1):
                farthest = max(farthest, i + nums[i])
            l = r + 1
            r = farthest
            res += 1
        return res