class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        l = max(nums) #[l,r] is the range, we need to minimize it
        r = res = sum(nums)# r is the max the sum of a subarray can be, we minimize it such that k subarrays can be formed
        while l <= r:
            ceil = (l + r)//2
            curr = 0
            parts = 1

            for n in nums:
                if n + curr > ceil:
                    parts += 1
                    curr = n
                else:
                    curr += n

            if parts <= k:
                res = min(res, ceil)
                r = ceil - 1
            else:
                l = ceil + 1
        
        return res
