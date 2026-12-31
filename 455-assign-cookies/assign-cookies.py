class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()
        i = 0
        j = 0
        k = 0
        while i<len(g) and j < len(s):
            if s[j]>=g[i]:
                k += 1
                i += 1
                j += 1
            else:
                j += 1
        return k