class Solution:

    def encode(self, strs: List[str]) -> str:
        s=[]
        for i in strs:
            l=len(i)
            s.append(str(l)+'#'+i)
        s="".join(s)
        return s
    def decode(self, s: str) -> List[str]:
        v=[]
        i=0
        while i<len(s):
            h=s.find('#',i)
            n=s[i:h]
            i=h+1
            n=int(n)
            st=s[i:i+n]
            v.append(st)
            i+=n
        return v





        
