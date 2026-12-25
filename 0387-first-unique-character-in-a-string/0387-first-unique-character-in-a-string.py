class Solution:
    def firstUniqChar(self, s: str) -> int:
        
        map={};
        for ch in s:
            if(ch in map):
                map[ch]+=1;
            else:
                map[ch]=1;
        for index,ch in enumerate(s):

            if map[ch] == 1:
                return index;
        return -1

       

            
 
        