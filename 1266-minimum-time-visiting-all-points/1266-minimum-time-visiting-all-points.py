class Solution:
    def minTimeToVisitAllPoints(self, points: list[list[int]]) -> int:
        x1,y1=points[0]
        time=0
        for i in range(1,len(points)):
            x2,y2=points[i]
            time+=max(abs(x2-x1), abs(y2-y1))
            x1,y1=points[i]
        return time