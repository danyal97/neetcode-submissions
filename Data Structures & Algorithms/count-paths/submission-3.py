class Solution:
    def uniquePaths(self, m: int, n: int) -> int:

        memo = {}
        def rec(i,j, ans):
            
            if (i,j) in memo:
                return memo[(i,j)]

            if i == m-1 and j == n-1:
                # print(ans)
                return 1
            if i < 0 or j < 0 or i > m or j > n:
                return 0
            
            final_ans = 0
            for l,k in ((0,1),(1,0)):
                if (i+l,j+k) not in ans:
                    ans.append((i+l,j+k))
                    final_ans +=rec(i+l,j+k,ans)
                    ans.pop(-1)
            memo[(i,j)] = final_ans
            return final_ans
        
        return (rec(0,0,[]))