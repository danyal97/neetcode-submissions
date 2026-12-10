class Solution:
    def reverseBits(self, n: int) -> int:

        i = 0
        ans = 0
        while n >0:
            m = n % 2
            if m == 1:
                ans+=(2**(32-i))
            n = n // 2
            i+=1
        return(ans//2)
        