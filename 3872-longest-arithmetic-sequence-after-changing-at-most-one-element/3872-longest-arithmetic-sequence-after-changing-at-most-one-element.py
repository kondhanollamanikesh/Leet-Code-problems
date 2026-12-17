class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        left = [1] * n
        right = [1] * n

        prev = nums[1] - nums[0]
        left[1] = 2

        for i in range(2, n):
            curr = nums[i] - nums[i-1]

            if curr == prev:
                left[i] = left[i-1] + 1
            else:
                left[i] = 2

            prev = curr

        prev = nums[n-1] - nums[n-2]
        right[n-2] = 2

        for i in range(n-3, -1, -1):
            curr = nums[i+1] - nums[i]

            if curr == prev:
                right[i] = right[i+1] + 1
            else:
                right[i] = 2

            prev = curr

        ans = max(max(left), max(right))

        ans = max(ans, right[1] + 1)
        ans = max(ans, left[n-2] + 1)

        for i in range(1, n-1):

            # Connect both sides
            d = nums[i+1] - nums[i-1]

            if d % 2 == 0:
                diff = d // 2

                l = 1
                r = 1

                if i > 1 and nums[i-1] - nums[i-2] == diff:
                    l = left[i-1]

                if i < n-2 and nums[i+2] - nums[i+1] == diff:
                    r = right[i+1]

                ans = max(ans, l + 1 + r)

            # Connect only left side
            if i > 1:
                diff = nums[i-1] - nums[i-2]
                ans = max(ans, left[i-1] + 1)

            # Connect only right side
            if i < n-2:
                diff = nums[i+2] - nums[i+1]
                ans = max(ans, right[i+1] + 1)

        return min(ans, n)
