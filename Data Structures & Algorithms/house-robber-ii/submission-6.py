class Solution:
    def rob(self, nums: List[int]) -> int:
        
        if len(nums) <= 3:
            return max(nums)
        cache = [-1] * len(nums)

        cache[0] = nums[0]
        cache[1] = nums[1]

        for i in range(0,len(nums)-1):
            v = cache[i]
            j = i+2
            while j < len(nums)-1:
                if v + nums[j] > cache[j]:
                    cache[j] = nums[j] + v
                j+=1
        print(cache)
        c1 = max(cache)


        cache = [-1] * len(nums)

        cache[0] = nums[0]
        cache[1] = nums[1]
        cache[2] = nums[2]

        for i in range(1,len(nums)):
            v = cache[i]
            j = i+2
            while j < len(nums):
                if v + nums[j] > cache[j]:
                    cache[j] = nums[j] + v
                j+=1
        c2 = max(cache)       
        print(cache)
# 
        return max(c1,c2)