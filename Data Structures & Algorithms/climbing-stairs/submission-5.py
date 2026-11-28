class Solution:
    def climbStairs(self, n: int) -> int:
        self.d = {}
        def rec(sum_, idx):
            if sum_ in self.d:
                return self.d[sum_]
            
            if sum_ > n:
                return 0
            if sum_ == n:
                
                return 1
            
            count = 0
            for i in (1,2):
                if sum_+i <= n:
                    count+=rec(sum_+i, idx+1)
                    self.d[sum_] = count
                    # print(sum_,count)      
            # self.d[idx] = count
            return count
        
        return rec(0, 0)

        # return self.count

        


        