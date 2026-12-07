from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        b = [[] for _ in range(len(nums) + 1)]
        for n, f in count.items():
            b[f].append(n)
        r = []
        for f in range(len(b) - 1, 0, -1):
            r.extend(b[f])
            if len(r) >= k:
                return r[:k]