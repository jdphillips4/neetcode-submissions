class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # given in sorted order
        # O( m + n) just 2 ptrs but can do better
        # O(log(m+n)), log algorithm is binary search
        
        # use lengths and find left partition by comparing rightmost w leftmost
        # if even: median = max(left part) + min(right part) // 2
        # to avoid edge case of only 1 partition add -inf and + inf to edges


        # make sure A is smaller of two, need total and half
        # run BST on A, look for correct left partition
        # need l, r, middle of each, and left and right of each are around middl
        # O(log(min(m,n)))

        A, B = nums1, nums2
        total = len(A) + len(B)
        half = total // 2 # floor divisision, total elements in left partition
        # A is smallest
        if len(A) > len(B):
            A, B = B, A

        l, r = 0, len(A) - 1 
        while True: 
            midA = (l + r) // 2 # index of middle of A
            midB = half - midA - 2 # index of middle of B

            Aleft = A[midA] if midA >=0 else float("-inf")
            Aright = A[midA + 1] if (midA + 1) < len(A) else float("inf")
            Bleft = B[midB] if midB >=0 else float("-inf")
            Bright = B[midB + 1] if (midB + 1) < len(B) else float("inf")

            if Aleft <= Bright and Bleft <= Aright:
                # found correct left partition, check odd or even
                if total % 2 == 1: #odd, will be in right partition (flooring)
                    return min(Aright, Bright)
                else:
                    return (min(Aright, Bright) + max(Aleft, Bleft)) / 2
            elif Aleft > Bright: # left has a too big value, shrink
                # too many elements from A, reduce size of left partition from A
                r = midA - 1
            else: # Bleft > A right, Aright needs bigger
                # increase size of left partition from A
                l = midA + 1
