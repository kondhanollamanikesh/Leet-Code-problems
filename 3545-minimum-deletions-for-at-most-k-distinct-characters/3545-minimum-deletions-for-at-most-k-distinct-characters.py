class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        hash_map = {}

        for i in range(len(s)):
            if s[i] not in hash_map:
                hash_map[s[i]] = 1
            else:
                hash_map[s[i]] += 1

        if len(hash_map) <= k:
            return 0

        res = len(hash_map) - k
        ans = 0

        for i in range(res):
            mini = min(hash_map, key=hash_map.get)
            ans += hash_map.pop(mini)
        return ans