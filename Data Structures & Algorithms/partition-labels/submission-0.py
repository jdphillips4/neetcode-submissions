class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        # split into as many subs as possible, but if use letter must use all
        # must find last of string you use, and any contained in that must also look for last of that one
        # hashmap char to LastIndex, then iterate through again and track size and end of partition
        # O(n) map char: lastIndex, track size and end of partition, append and reset size at end of partition

        lastIndex = {} # char: lastIndex
        for i, c in enumerate(s):
            lastIndex[c] = i # will update each time until last occurence

        res = []
        size = 0
        end = 0 
        for i, c in enumerate(s):
            size += 1
            end = max(end, lastIndex[c])
            if i == end:
                res.append(size)
                size = 0 # remember to reset size
        return res