class Solution:
    def findMin(self, nums: List[int]) -> int:
        lo = 0
        hi = len(nums)-1
        mid = (lo+hi)//2
        minimum = nums[mid]
        while lo < hi:
            mid = (lo+hi)//2
            minimum = min(minimum,nums[mid])
            #then it is in right half
            if nums[mid] > nums[hi]:
                lo = mid+1
            else:
                hi = mid
            print(lo)
        mid = (lo+hi)//2
        minimum = min(minimum,nums[mid])
        print(mid)

        return minimum