class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        nums_copy = nums.copy()

        for _ in range(k):
            updated = nums_copy.copy()

            for i in range(len(nums)):
                if i > 0 and nums_copy[i] > nums_copy[i - 1]:
                    updated[i] += 1

                if i < len(nums) - 1 and nums_copy[i] <= nums_copy[i + 1]:
                    updated[i] -= 1

            nums_copy = updated

        return nums_copy