class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        w={}
        for i in strs:
            t=tuple(sorted(i))
            if t in w:
                w[t].append(i)
            else:
                w[t]=[i]
        return list(w.values())
        

        

        
        