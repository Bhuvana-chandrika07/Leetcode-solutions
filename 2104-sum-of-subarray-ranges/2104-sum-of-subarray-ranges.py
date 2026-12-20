class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        def sum_subarray_mins(arr: list[int]) -> int:
            stack = []
            total = 0
            for i in range(n + 1):
                cur = arr[i] if i < n else float("-inf")
                while stack and arr[stack[-1]] > cur:
                    mid = stack.pop()
                    left = mid - stack[-1] if stack else mid + 1
                    right = i - mid
                    total += arr[mid] * left * right
                stack.append(i)
            return total

        max_sum = sum_subarray_mins([-x for x in nums]) * -1
        min_sum = sum_subarray_mins(nums)
        return max_sum - min_sum
