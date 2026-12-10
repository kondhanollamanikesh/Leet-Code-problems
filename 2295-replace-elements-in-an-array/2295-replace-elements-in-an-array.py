class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        hash_map = {}

        # Store each number and its index
        for i in range(len(nums)):
            hash_map[nums[i]] = i

        # Apply operations in order
        for i, j in operations:
            index = hash_map[i]

            nums[index] = j

            del hash_map[i]
            hash_map[j] = index

        return nums