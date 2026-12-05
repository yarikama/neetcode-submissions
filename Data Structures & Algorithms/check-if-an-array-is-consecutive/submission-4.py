class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        n = len(nums)

        if n == 1:
            return True

        min_val = min(nums)

        for i in range(n):
            nums[i] -= min_val
            if nums[i] >= n:
                return False

        for i in range(n):
            # Keep swapping 'till it settles down
            while i != nums[i]:
                new_i = nums[i]

                if new_i == nums[new_i]:
                    return False
                
                nums[i], nums[new_i] = nums[new_i], nums[i]

        return True
                
        
