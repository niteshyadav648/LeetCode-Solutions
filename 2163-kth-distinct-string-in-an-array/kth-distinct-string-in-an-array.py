class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = {}
        for w in arr:
            freq[w] = freq.get(w,0) + 1
        
        ans = []
        a = 0
        for w in arr:
            if freq[w] == 1:
                ans.append(w)
                a += 1
        if a>=k:
            return ans[k-1]
        else:
            return ""