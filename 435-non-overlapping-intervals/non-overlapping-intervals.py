class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort()
        count = 0
        prev_end = intervals[0][1]
        for i in range(1,len(intervals)):
            if prev_end > intervals[i][0]:
                count += 1
                prev_end = min(prev_end,intervals[i][1])
            else:
                prev_end = intervals[i][1]
        return count