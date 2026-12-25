class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        total = 0
        curr_max = curr_min = 0
        maxi = float('-inf')
        mini = float('inf')

        for num in nums:
            total += num

            curr_max = max(num, curr_max + num)
            maxi = max(maxi, curr_max)

            curr_min = min(num, curr_min + num)
            mini = min(mini, curr_min)

        if maxi < 0:
            return maxi

        return max(maxi, total - mini)