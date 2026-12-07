class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack=[]
        n=len(heights)
        maxi=0
        for i in range(n):
            while stack and heights[stack[-1]]>heights[i]:
                index=stack.pop()
                height=heights[index]
                if stack:
                    left=stack[-1]
                else:
                    left=-1
                right=i
                width=right-left-1
                area=height*width
                maxi=max(maxi,area)
            stack.append(i)

        while stack:
            index=stack.pop()
            height=heights[index]
            if stack:
                left=stack[-1]
            else:
                left=-1
            right=n
            width=right-left-1
            area=height*width
            maxi=max(maxi,area)
        return maxi
        
        