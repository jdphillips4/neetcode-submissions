class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # add to hashmap contains duplicate O(n) space
        # but want O(1) space
        # dups = set()
        # for num in nums:
        #     if num in dups:
        #         return num
        #     dups.add(num)
        # return -1

        # n + 1 integers in range(1, n), O(n) time, O(1) spce
        # linked list cycle, Floyd's alg: fast slow pointers

        # think of values at index as ptrs, then there will be a cycle
        # start at i=0 since 1-n are values
        # identify the start of a cycle
        # slow fast intersects, leave slow then have another slow ptr at start 
        # and both slows go by 1 until intersect

        # distance between start of cycle of both slows is the same
        # 2slow = fast, 2(p+c-x) = p+2c-x, x=p

        
        slow = 0
        fast = 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        # at intersection
        newSlow = 0
        while newSlow != slow:
            newSlow = nums[newSlow]
            slow = nums[slow]
        # now at point
        return slow

