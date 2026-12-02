class Solution:
    def minimumPairRemoval(self, nums: list[int]) -> int:
        def is_non_decreasing(arr: list[int]) -> bool:
            return all(arr[i] <= arr[i + 1] for i in range(len(arr) - 1))

        ops = 0
        while not is_non_decreasing(nums):
            min_sum = float("inf")
            best_idx = 0

            for i in range(len(nums) - 1):
                pair_sum = nums[i] + nums[i + 1]
                if pair_sum < min_sum:
                    min_sum = pair_sum
                    best_idx = i

            nums[best_idx : best_idx + 2] = [nums[best_idx] + nums[best_idx + 1]]
            ops += 1

        return ops