class Solution:
    def countBits(self, n: int) -> List[int]:

        def helper(n2):
            c = 0
            while n2:
                m = n2 % 2
                if m == 1:
                    c+=1
                n2 = n2 // 2
            
            return c
        
        return [helper(i) for i in range(n+1)]
        # print()
        