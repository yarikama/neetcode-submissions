class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        n = len(nums)

        if n == 1:
            return True

        min_num = min(nums)

        for i in range(n):
            nums[i] -= min_num
            if nums[i] >= n:
                return False

        for i in range(n):
            while nums[i] != i:
                new_i = nums[i]
                if new_i == nums[new_i]:
                    return False

                nums[i], nums[new_i] = nums[new_i], nums[i]

        return True


                
