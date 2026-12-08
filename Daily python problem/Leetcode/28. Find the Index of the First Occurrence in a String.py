class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if len(haystack)<0:
           return -1
        

        index = 0
        window =""
        
        
        for i in haystack:
            window += i
          
            if len(window)>len(needle):
               window=window[1:]
               index+=1
          
            if window == needle:
               return index
             
        return -1
