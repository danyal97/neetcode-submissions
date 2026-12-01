class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        d = {}
        def rec(i, ans):
            if ans in d:
                return d[ans]
            if i > n:
                return 0
            if i == n:
                return 1
            if s[i] == "0":
                return 0
            count = 0 
            if int(s[i]) >= 1 and int(s[i]) <= 26:
                count+=rec(i+1, ans + s[i])
                d[ans] = count
            if i+1 < n and int(s[i] + s[i+1]) >=1 and int(s[i] + s[i+1]) <=26 :
                count+=rec(i+2,  ans + s[i]+ s[i+1])
                d[ans] = count
            
            return count
        return rec(0, "")
        # return self.count