class Solution:
    def findPeakElement(self, nums: List[int]) -> int:

        l , r = 0, len(nums) - 1
        while l <= r:
            mid = (l + r)//2
            left_ele = nums[mid - 1] if mid - 1 >= 0 else float('-inf')
            right_ele = nums[mid + 1] if mid + 1 < len(nums) else float('-inf')

            if left_ele >= nums[mid]:
                r = mid - 1
            elif right_ele > nums[mid]:
                l = mid + 1
            else:
                return mid
        