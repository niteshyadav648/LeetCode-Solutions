class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        left = 0
        ans = {}
        maxi = 0
        for right in range(len(fruits)):
            ans[fruits[right]] = ans.get(fruits[right],0)+1
            while len(ans)>2:
                ans[fruits[left]] -=1
                if ans[fruits[left]] == 0:
                    del ans[fruits[left]]

                left += 1

            maxi = max(maxi, right - left + 1)

        return maxi