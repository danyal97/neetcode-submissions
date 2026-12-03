class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        max_i, min_i = 1, 1
        final_ans = nums[0]
        for n in nums:
            if n == 0:
                max_i, min_i = 1, 1
            
            tmp = n*max_i
            max_i = max(tmp, n*min_i, n)
            min_i = min(tmp, n*min_i, n)

            final_ans = max(max_i, final_ans)
        
        return final_ans
