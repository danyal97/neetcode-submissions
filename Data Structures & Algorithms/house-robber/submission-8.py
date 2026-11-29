class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) <= 2:
            return max(nums)
        cache = [-1] * len(nums)

        cache[0] = nums[0]
        cache[1] = nums[1]

        for i in range(0,len(nums)):
            v = cache[i]
            j = i+2
            while j < len(nums):
                if v + nums[j] > cache[j]:
                    cache[j] = nums[j] + v
                j+=1
        
        # print(cache)
        return max(cache)