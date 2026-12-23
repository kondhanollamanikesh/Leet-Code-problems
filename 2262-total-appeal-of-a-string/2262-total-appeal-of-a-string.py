class Solution:
    def substring(self, s):
        last = {}
        dp = [0] * len(s)

        for i in range(len(s)):
            dp[i] = self.counter(s[i], i, last, dp)

            last[s[i]] = i

        return sum(dp)

    def counter(self, ch, i, last, dp):
        prev = dp[i-1] if i > 0 else 0

        return prev + (i - last.get(ch, -1))

    def appealSum(self, s: str) -> int:
        return self.substring(s)