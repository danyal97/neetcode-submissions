class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        intervals = sorted(intervals, key = lambda x: x[0])
        ans = []
        i = 0
        while i < len(intervals):
            x = intervals[i][0]
            y = intervals[i][1]
            while i + 1 < len(intervals) and y >= intervals[i+1][0]:
                y = max(y, intervals[i+1][1])
                x = min(x, intervals[i+1][0])
                i+=1
            ans.append([x,y])
            i+=1
        return(ans)
            
            
