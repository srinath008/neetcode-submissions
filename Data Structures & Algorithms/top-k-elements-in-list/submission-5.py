from collections import Counter
import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d=Counter(nums)
        h=[]
        for n,f in d.items():
            heapq.heappush(h, (f,n))
            if len(h)>k:
                heapq.heappop(h)
        return [n for f,n in h]
