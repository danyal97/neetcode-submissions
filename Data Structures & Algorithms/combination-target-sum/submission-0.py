class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:


        def rec(arr, s,st):

            if s > target:
                return
            if s == target:
                return [arr]
            a = []
            for i in range(st, len(nums)):
                aa = rec(arr+[nums[i]], s+ nums[i], i)
                if aa != None and len(aa)>=1:
                    a = a + aa.copy()
                    # print(aa)
            return a
        
        return(rec([],0, 0))
        # return []
        