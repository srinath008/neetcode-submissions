class Solution:

    def encode(self, strs: List[str]) -> str:
        s=''
        for i in strs:
            l=len(i)
            s+=str(l)+'#'+i
        return s
    def decode(self, s: str) -> List[str]:
        v=[]
        i=0
        while i<len(s):
            if s[i].isnumeric():
                n=''
                while s[i]!='#':
                    n+=s[i]
                    i+=1
                i+=1
                n=int(n)
                st=s[i:i+n]
                v.append(st)
            i+=n
        return v





        
