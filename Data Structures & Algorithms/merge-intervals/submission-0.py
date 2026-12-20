class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # merge all overlapping
        # if Aend < Bend and Aend> Bstart or Astart>Bstart and Astart < Bend
        # then merge, set to smallest start and largest end

        # how to optimize? sort the intervals first, dont have to compare all
        # draw numberline for interval problems
        # sort first, O(nlogn) n= number of intervals

        intervals.sort(key = lambda i : i[0]) # sort by start time
        output = [intervals[0]]

        for start, end in intervals[1:]:
            lastEnd = output[-1][1]
            if start <= lastEnd:
                #overlapping, merge
                output[-1][1] = max(lastEnd, end)
            else:
                output.append([start, end])
        return output

# sort by start time, check last of outputs end and either replace if overlap or append
# O(nlogn)