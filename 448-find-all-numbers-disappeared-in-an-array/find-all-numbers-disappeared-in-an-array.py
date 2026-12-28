class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        i = 0
        ans =[]
        while i<len(nums):
            corr = nums[i]-1
            if nums[i] !=nums[corr]:
                nums[i],nums[corr] = nums[corr],nums[i]
            else:
                i += 1
        for i in range(len(nums)):
            if  nums[i] != i+1:
                ans.append(i+1)
        return ans