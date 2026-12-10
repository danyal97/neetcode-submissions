class Solution:
    def missingNumber(self, nums: List[int]) -> int:

        n = len(nums)
        xor = n
        for i in range(0, n):
            xor = xor ^i ^ nums[i]
        return(xor)