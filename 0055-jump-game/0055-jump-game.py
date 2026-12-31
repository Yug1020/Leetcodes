class Solution:
    def canJump(self, nums: list[int]) -> bool:
        majal = -1

        for i in range(len(nums)):
            if i > 0 and majal < i:
                break

            total = nums[i] + i

            if majal < total:
                majal = total
            
            if majal >= len(nums) - 1:
                print(majal, len(nums))
                return True
            
        return False