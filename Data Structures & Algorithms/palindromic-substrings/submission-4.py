class Solution:
    def countSubstrings(self, s: str) -> int:

        count = 0
        n = len(s)
        for i in range(0, n):
            l  = i - 1
            count+=1
            while l >= 0 and s[i] == s[l]:
                l-=1
                count+=1
            r = i + 1

            while l >= 0 and r < n and s[l] == s[r]:
                l-=1
                r+=1
                count+=1

        
        return count