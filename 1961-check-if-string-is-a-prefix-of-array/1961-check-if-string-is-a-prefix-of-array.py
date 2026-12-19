class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        prefix=""
        for i in words:
            prefix+=i
            if len(prefix)==len(s) and prefix==s:
                return True
            elif prefix==s[:len(prefix)]:
                continue
            else:
                return False
        if len(prefix)!=len(s):
            return False