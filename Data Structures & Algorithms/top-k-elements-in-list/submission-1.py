class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        w={}
        for i in nums:
            if i in w:
                w[i]+=1
            else:
                w[i]=1
        d=sorted(w, key=w.get, reverse=True)
        return d[:k]
        