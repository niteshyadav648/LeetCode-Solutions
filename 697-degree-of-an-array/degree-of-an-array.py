class Solution:
    def findShortestSubArray(self, nums: list[int]) -> int:
        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        max_freq = max(freq.values())
        ans = len(nums)

        for num, count in freq.items():
            if count == max_freq:
                first = nums.index(num)
                last = len(nums) - 1 - nums[::-1].index(num)

                ans = min(ans, last - first + 1)

        return ans