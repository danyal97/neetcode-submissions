class Solution:
    def longestPalindrome(self, s: str) -> str:
        if len(s) == 1:
            return s
        i = 0
        j = 0
        ln = 0
        ans = s[0]
        while i < len(s):
            l = i - 1
            while l>=0 and s[i] == s[l]:
                # print(s[l:r])
                if i-l > ln:
                    ans = s[l:i+1]
                    ln = i - l
                l-=1

            r = i + 1
            while l>=0 and r < len(s) and s[r] == s[l]:
                # print(s[l:r+1])
                if r-l > ln:
                    ans = s[l:r+1]
                    ln = r - l
                r+=1
                l-=1

            i+=1
        
        return ans



        

        