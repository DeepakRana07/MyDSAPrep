class Solution:
    def isAnagram(self, s: str, t: str) -> bool:


       map={};

       for i in s :
        if i in map:
            map[i]+=1;
        else:
            map[i]=1 


       for j in t :
         if j in map:
            map[j]-=1;
         else:
            map[j]=-1;  

       for ch in map.values():
        if ch!=0:
            return False;
       return True;        

        

       
        



       
       