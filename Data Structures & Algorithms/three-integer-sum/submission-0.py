class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        seen = set()
        output = []

        nums.sort()

        for i in range(len(nums)):
            left = i + 1
            right = len(nums) - 1
            diff = -1*(nums[i])

            while left < right:
                if nums[left] + nums[right] == diff:
                    if (nums[i], nums[left], nums[right]) not in seen:
                        output.append((nums[i], nums[left], nums[right]))
                        seen.add((nums[i], nums[left], nums[right]))
                    left += 1
                elif nums[left] + nums[right] > diff:
                    right -= 1
                elif nums[left] + nums[right] < diff:
                    left += 1

        return output






        