class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        w={}
        for i in nums:
            if i in w:
                w[i]+=1
            else:
                w[i]=1
        b = [[] for _ in range(len(nums)+1)]
        for n,f in w.items():
            b[f-1].append(n)
        b=[x for x in b if x][::-1]
        r=[]
        for i in b:
            r.extend(i)
        return r[:k]
