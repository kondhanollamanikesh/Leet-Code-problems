class Solution:
    def solve(self, length_):
        return (length_ + 2) // 3

    def minLights(self, lights: list[int]) -> int:
        n = len(lights)

        diff = [0] * (n + 1)

        
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                diff[left] += 1
                diff[right + 1] -= 1

        count = 0
        dark = 0
        ans = 0

        for i in range(n):
            count += diff[i]

            if count == 0:
                dark += 1
            else:
                ans += self.solve(dark)
                dark = 0

        ans += self.solve(dark)

        return ans
