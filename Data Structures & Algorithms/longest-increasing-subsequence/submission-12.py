class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        # dp = [0] * len(nums)
        # dp[0] = 1

        # for i in range(1, len(nums)):
        #     val = nums[i]
        #     j = i - 1
        #     while j>=0 and val < nums[j]:
        #         # dp[i] = dp[i] + 1
        #         j-=1
        #     # print(j)
        #     if j>=0:
        #         dp[i] = dp[j] + 1
        
        # return max(dp)



        # self.a = 0
        d = {}
        n = len(nums)
        def rec(ans, s):
            if s in d:
                return d[s]

            best = 0
            for i in range(s, n):
                if nums[i] > ans:
                    best = max(rec(nums[i], i+1)+1, best)
                    
            d[s] = best

            return d[s]

        return rec(float("-inf"),0)

        # return self.a
        

        