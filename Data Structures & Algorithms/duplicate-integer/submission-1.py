class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        for i in nums:
            if n.count(i)>1:
                return true
                break
        return false
        