class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights)-1
        water = (right-left)*min(heights[left],heights[right])

        while left < right:
            if (heights[left] < heights[right]):
                left+=1
            else:
                right -=1
            water = max(water, (right-left)*min(heights[left],heights[right]))
        
        print(water)
        return water
