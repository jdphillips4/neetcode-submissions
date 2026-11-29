"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # room = no conflicts
        # minimum numrooms = maximum number of overlapping at a time

        # sort rooms, look for overlaps

        # sort start and end in separate arrays, track count by start < end
        # pop end first if equal for edge case
        start = sorted([i.start for i in intervals])
        end = sorted([i.end for i in intervals])

        maxCount = 0
        count = 0
        s, e = 0, 0

        while s < len(intervals):
            if start[s] < end[e]:
                s += 1
                count += 1
            else:
                e += 1
                count -= 1
            maxCount = max(maxCount, count)
        return maxCount
