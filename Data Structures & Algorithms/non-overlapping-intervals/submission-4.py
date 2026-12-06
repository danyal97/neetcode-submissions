class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:

        i = 0
        # intervals = sorted(intervals, key = lambda x: x[1])
        intervals = sorted(intervals, key = lambda x: x[0])
        intervals = sorted(intervals, key = lambda x: x[1])
        count = 0
        # print(intervals)
        while i < len(intervals):
            x = intervals[i][0]
            y = intervals[i][1]

            while i + 1 < len(intervals) and y > intervals[i+1][0]:
                # y = max(y, intervals[i+1][1])
                count+=1
                i+=1
            i+=1
        return count
        