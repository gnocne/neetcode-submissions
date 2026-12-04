class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums)-1
        while l < r:
            print(nums[l], nums[r])
            if nums[l] < nums[r]:
                r -= 1
            elif nums[l] > nums[r]:
                l += 1
            elif nums[l] <= nums[r]:
                return nums[l]
            elif nums[r] <= nums[l]:
                return nums[r]
        return nums[l]