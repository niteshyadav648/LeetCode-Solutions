class Solution:
    def secondHighest(self, s: str) -> int:
        ans = []
        nu = ['1','2','3','4','5','6','7','8','9','0']
        for ch in s:
            if ch in nu:
                ans.append(int(ch))
        result = list(set(ans))
        result.sort()
        k = result[::-1]
        if len(k)>1:
            return k[1]
        else:
            return -1