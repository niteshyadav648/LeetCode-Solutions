class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        freq = {}
        for num in edges:
            freq[num[0]] = freq.get(num[0],0)+1
            freq[num[1]] = freq.get(num[1],0)+1
            if freq[num[0]]>1 :
                return num[0]
            elif freq[num[1]]>1:
                return num[1]
            else:
                continue
