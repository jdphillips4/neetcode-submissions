class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # sort and keep leftmost unique
        # loop through and do sliding window also

        res = []
        nums = sorted(nums)
        
        for i in range(len(nums)):
            # check repeat value
            if (i > 0 and nums[i] == nums[i-1]):
                continue
            
            l = i + 1
            r = len(nums) - 1
            while l < r:
                threeSum = nums[i] + nums[l] + nums[r]
                if threeSum < 0: # too small, grow
                    l += 1
                elif threeSum > 0: # too big, shrink
                    r -= 1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    l +=1 # change l
                    while nums[l] == nums[l-1] and l < r:
                        l += 1 # make sure l unique
        return res
