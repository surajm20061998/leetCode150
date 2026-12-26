class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        charToIndexMap = {}
        for i,c in enumerate(s):
            charToIndexMap[c] = i
        res = []
        size, end = 0,0
        for i,c in enumerate(s):
            size+=1
            end = max(end, charToIndexMap[c])

            if i==end:
                res.append(size)
                size=0
        return res
        