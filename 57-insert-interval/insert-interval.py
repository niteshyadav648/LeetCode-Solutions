class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        ans = []
        for curr in intervals:
            if curr[1] < newInterval[0]:
                ans.append(curr)
            elif curr[0] <= newInterval[1]:
                newInterval[0] = min(curr[0],newInterval[0])
                newInterval[1] = max(curr[1],newInterval[1])
            else:
                ans.append(newInterval)
                newInterval = curr
        ans.append(newInterval)
        return ans