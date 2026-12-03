class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        mx, mn = 1,1
        ans = nums[0]
        for n in nums:

            if n == 0:
                mx,mn = 1,1
            
            tm = n*mx
            mx = max(tm, n*mn, n)
            mn = min(tm, n*mn, n)

            ans = max(mx,ans)

            # print(mx,mn)
        return ans