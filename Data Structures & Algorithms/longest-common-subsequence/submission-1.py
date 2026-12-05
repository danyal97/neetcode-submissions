class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        memo = {}
        def rec(i, j):
            # print(i,j)
            if (i,j) in memo:
                return memo[(i,j)]
                
            if i == len(text1) or j == len(text2):
                return 0
            best = 0
            if text1[i] == text2[j]:
                best = max(rec(i+1,j+1)+1, best)
            
            
            best = max(rec(i+1,j), rec(i,j+1), best)
            
            # print(i,j,best)
            memo[(i,j)]=best
            return best
        # print(memo)
        return rec(0,0)