class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        mapp = {}
        for i in strs:
            s = sorted(i)
            s = ''.join(s)
            if s in mapp:
                mapp[s].append(i)
            else:
                mapp[s] = [i]
        
        return list(mapp.values())
