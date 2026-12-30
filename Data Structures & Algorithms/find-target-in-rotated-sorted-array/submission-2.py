class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo = 0
        hi = len(nums)-1

        while lo < hi:
            mid = (hi+lo)//2
            if nums[mid] == target:
                return mid
            # right half is sorted
            elif nums[lo] > nums[mid]:
                if nums[mid] < target <= nums[hi]:
                    lo = mid+1
                else:
                    hi = mid
            # left half is sorted
            elif nums[hi] < nums[mid]:
                if nums[mid] > target >= nums[lo]:
                    hi = mid
                else:
                    lo = mid+1
            # both are sorted
            else:
                if nums[mid] < target:
                    lo = mid+1
                else:
                    hi = mid
        if nums[lo] == target:
            return lo  
        return -1